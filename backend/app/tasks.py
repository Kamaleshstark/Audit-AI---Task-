from datetime import datetime
from pathlib import Path
from typing import Dict, Any

from sqlalchemy.orm import Session

from .database import SessionLocal
from . import models


def _get_db() -> Session:
    return SessionLocal()


def dummy_pipeline_logic(local_path: str) -> Dict[str, Any]:
    
    return {
        "overall_score": 85.0,
        "summary": f"Auto-analysis of file: {Path(local_path).name}.",
        "compliance_flags": {
            "greeting_used": True,
            "disclosure_of_recording": True,
        },
        "details": {
            "note": "Stub result. Replace dummy_pipeline_logic with real ML pipeline."
        },
    }


def _run_process_call(call_id: int, s3_path: str, template_id: int) -> None:
    
    db = _get_db()
    try:
        call = db.query(models.Call).filter(models.Call.call_id == call_id).first()
        if not call:
            return

        call.status = models.CallStatus.processing.value
        db.commit()

        result_json = dummy_pipeline_logic(s3_path)

        evaluation = models.EvaluationResult(
            call_id=call.call_id,
            overall_score=result_json.get("overall_score"),
            summary=result_json.get("summary"),
            compliance_flags=result_json.get("compliance_flags"),
            full_json_output=result_json,
        )
        db.add(evaluation)
        call.status = models.CallStatus.completed.value
        call.processed_at = datetime.utcnow()
        db.commit()
    except Exception:
        db.rollback()
        raise
    finally:
        db.close()

try:
    from .celery_app import celery_app

    if celery_app is not None:
        @celery_app.task(bind=True, max_retries=3)
        def process_call_task(self, call_id: int, s3_path: str, template_id: int) -> None:
            try:
                _run_process_call(call_id, s3_path, template_id)
            except Exception as exc:
                raise self.retry(exc=exc, countdown=30)
    else:
        def process_call_task(*args, **kwargs):  # type: ignore
            pass
except Exception:
    def process_call_task(*args, **kwargs):  # type: ignore
        pass
