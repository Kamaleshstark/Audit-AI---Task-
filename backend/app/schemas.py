from datetime import datetime
from typing import Optional, Any, Dict

from pydantic import BaseModel, EmailStr

from .models import UserRole


class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"


class TokenData(BaseModel):
    user_id: int
    role: UserRole


class UserBase(BaseModel):
    email: EmailStr
    role: UserRole


class UserCreate(BaseModel):
    email: EmailStr
    password: str
    role: UserRole = UserRole.agent


class UserOut(UserBase):
    id: int
    created_at: datetime

    class Config:
        from_attributes = True


class ScoringTemplateBase(BaseModel):
    name: str
    system_prompt: str
    json_schema: Dict[str, Any]


class ScoringTemplateOut(ScoringTemplateBase):
    template_id: int
    created_at: datetime

    class Config:
        from_attributes = True


class CallCreateResponse(BaseModel):
    call_id: int
    status: str


class CallOut(BaseModel):
    call_id: int
    status: str
    template_id: Optional[int]
    duration_seconds: Optional[int]
    processed_at: Optional[datetime]

    class Config:
        from_attributes = True


class EvaluationResultOut(BaseModel):
    call_id: int
    overall_score: Optional[float]
    summary: Optional[str]
    compliance_flags: Optional[Dict[str, Any]]
    full_json_output: Optional[Dict[str, Any]]

    class Config:
        from_attributes = True

