from io import BytesIO
import uuid

from fastapi import FastAPI, Depends, UploadFile, File, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session

from . import models, schemas, auth, storage, tasks
from .config import settings
from .database import Base, engine, get_db

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Audit AI MVP", openapi_url="/api/openapi.json")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.post("/api/token", response_model=schemas.Token)
def login_for_access_token(
    form_data: OAuth2PasswordRequestForm = Depends(),
    db: Session = Depends(get_db),
):
    user = auth.authenticate_user(db, form_data.username, form_data.password)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    access_token = auth.create_access_token(
        data={"sub": str(user.id), "role": user.role.value}
    )
    return {"access_token": access_token, "token_type": "bearer"}


@app.post("/api/users", response_model=schemas.UserOut)
def create_user(user_in: schemas.UserCreate, db: Session = Depends(get_db)):
    existing = auth.get_user_by_email(db, user_in.email)
    if existing:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST, detail="Email already registered"
        )
    user = models.User(
        email=user_in.email,
        password_hash=auth.get_password_hash(user_in.password),
        role=user_in.role,
    )
    db.add(user)
    db.commit()
    db.refresh(user)
    return user




@app.get("/api/templates", response_model=list[schemas.ScoringTemplateOut])
def list_templates(
    db: Session = Depends(get_db),
    current_user: models.User = Depends(auth.get_current_user),
):
    # Allow all authenticated users to see templates (needed for upload page)
    templates = db.query(models.ScoringTemplate).all()
    return templates


@app.post("/api/templates", response_model=schemas.ScoringTemplateOut)
def create_template(
    template_in: schemas.ScoringTemplateBase,
    db: Session = Depends(get_db),
    _: models.User = Depends(auth.require_role(models.UserRole.manager, models.UserRole.admin, models.UserRole.cxo)),
):
    tpl = models.ScoringTemplate(
        name=template_in.name,
        system_prompt=template_in.system_prompt,
        json_schema=template_in.json_schema,
    )
    db.add(tpl)
    db.commit()
    db.refresh(tpl)
    return tpl


@app.post("/api/upload", response_model=schemas.CallCreateResponse)
async def upload_call(
    template_id: int,
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
    current_user: models.User = Depends(auth.get_current_user),
):
   
    if not file.filename.lower().endswith((".wav", ".mp3", ".zip")):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Only WAV, MP3, or ZIP files are supported",
        )

    content = await file.read()
    if not content:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST, detail="Empty file not allowed"
        )

    object_name = f"{current_user.id}/{uuid.uuid4()}_{file.filename}"
    storage.upload_fileobj(BytesIO(content), object_name, length=len(content))

    call = models.Call(
        user_id=current_user.id,
        template_id=template_id,
        s3_path=object_name,
        status=models.CallStatus.queued.value,
    )
    db.add(call)
    db.commit()
    db.refresh(call)

    # Local mode: run task synchronously. Docker mode: enqueue Celery task
    if settings.use_local_storage:
        tasks._run_process_call(call.call_id, call.s3_path, call.template_id)
    else:
        tasks.process_call_task.delay(call.call_id, call.s3_path, call.template_id)

    return schemas.CallCreateResponse(call_id=call.call_id, status=call.status)


@app.get("/api/calls/{call_id}", response_model=schemas.CallOut)
def get_call(
    call_id: int,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(auth.get_current_user),
):
    call = db.query(models.Call).filter(models.Call.call_id == call_id).first()
    if not call:
        raise HTTPException(status_code=404, detail="Call not found")
    if call.user_id != current_user.id and current_user.role == models.UserRole.agent:
        raise HTTPException(status_code=403, detail="Not authorized to view this call")
    return call


@app.get(
    "/api/calls/{call_id}/results", response_model=schemas.EvaluationResultOut | None
)
def get_call_results(
    call_id: int,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(auth.get_current_user),
):
    call = db.query(models.Call).filter(models.Call.call_id == call_id).first()
    if not call:
        raise HTTPException(status_code=404, detail="Call not found")
    if call.user_id != current_user.id and current_user.role == models.UserRole.agent:
        raise HTTPException(status_code=403, detail="Not authorized to view this call")

    result = (
        db.query(models.EvaluationResult)
        .filter(models.EvaluationResult.call_id == call_id)
        .first()
    )
    return result


@app.get("/api/users/me", response_model=schemas.UserOut)
def get_current_user_info(
    current_user: models.User = Depends(auth.get_current_user),
):
    return current_user


@app.get("/api/calls/my", response_model=list[schemas.CallOut])
def get_my_calls(
    db: Session = Depends(get_db),
    current_user: models.User = Depends(auth.get_current_user),
):
    calls = db.query(models.Call).filter(models.Call.user_id == current_user.id).order_by(models.Call.call_id.desc()).limit(50).all()
    return calls


@app.get("/api/dashboard/metrics")
def get_dashboard_metrics(
    db: Session = Depends(get_db),
    current_user: models.User = Depends(auth.get_current_user),
):
    from sqlalchemy import func
    from datetime import datetime, timedelta

    # Base query - filter by user role
    if current_user.role == models.UserRole.agent:
        calls_query = db.query(models.Call).filter(models.Call.user_id == current_user.id)
    elif current_user.role == models.UserRole.manager:
        # Managers see their team's calls (simplified: same department)
        calls_query = db.query(models.Call).join(models.User).filter(
            models.User.department == current_user.department
        )
    else:
        # CXO/Admin see all calls
        calls_query = db.query(models.Call)

    total_calls = calls_query.count()
    completed_calls = calls_query.filter(models.Call.status == models.CallStatus.completed.value).count()

    # Average score
    avg_score = (
        db.query(func.avg(models.EvaluationResult.overall_score))
        .join(models.Call)
        .filter(models.Call.status == models.CallStatus.completed.value)
    )
    if current_user.role == models.UserRole.agent:
        avg_score = avg_score.filter(models.Call.user_id == current_user.id)
    elif current_user.role == models.UserRole.manager:
        avg_score = avg_score.join(models.User).filter(models.User.department == current_user.department)

    avg_score_result = avg_score.scalar() or 0.0

    # Calls today
    today = datetime.utcnow().date()
    calls_today_query = calls_query.filter(
        func.date(models.Call.processed_at) == today
    )
    calls_today = calls_today_query.count()

    # Calls this week
    week_ago = datetime.utcnow() - timedelta(days=7)
    calls_this_week = calls_query.filter(models.Call.processed_at >= week_ago).count()

    return {
        "total_calls": total_calls,
        "completed_calls": completed_calls,
        "average_score": float(avg_score_result),
        "calls_today": calls_today,
        "calls_this_week": calls_this_week,
    }


@app.get("/api/health")
def health_check():
    """Health check endpoint"""
    return {"status": "ok", "message": "Backend is running"}


@app.get("/")
def root():
    """Root endpoint"""
    return {"message": "Audit AI API", "docs": "/docs", "health": "/api/health"}

