from datetime import datetime
import enum
import uuid

from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, Float, JSON, Enum
from sqlalchemy.orm import relationship
from sqlalchemy.types import TypeDecorator, String as SAString

from .database import Base


# Works with both SQLite and PostgreSQL
class GUID(TypeDecorator):
    impl = SAString(36)
    cache_ok = True

    def process_bind_param(self, value, dialect):
        if value is None:
            return None
        return str(value)

    def process_result_value(self, value, dialect):
        if value is None:
            return None
        return uuid.UUID(value)


class UserRole(str, enum.Enum):
    agent = "Agent"
    manager = "Manager"
    cxo = "CXO"
    admin = "Admin"


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, index=True, nullable=False)
    password_hash = Column(String, nullable=False)
    role = Column(Enum(UserRole), nullable=False, default=UserRole.agent)
    department = Column(String, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)

    calls = relationship("Call", back_populates="user")


class ScoringTemplate(Base):
    __tablename__ = "scoring_templates"

    template_id = Column(Integer, primary_key=True, index=True)
    name = Column(String(50), nullable=False)
    system_prompt = Column(String, nullable=False)
    json_schema = Column(JSON, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)

    calls = relationship("Call", back_populates="template")


class CallStatus(str, enum.Enum):
    queued = "queued"
    processing = "processing"
    completed = "completed"
    failed = "failed"


class Call(Base):
    __tablename__ = "calls"

    call_id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    template_id = Column(Integer, ForeignKey("scoring_templates.template_id"))
    batch_id = Column(GUID, default=uuid.uuid4, nullable=True)
    s3_path = Column(String(255), nullable=True)
    status = Column(String(50), default=CallStatus.queued.value)
    duration_seconds = Column(Integer, nullable=True)
    processed_at = Column(DateTime, nullable=True)

    user = relationship("User", back_populates="calls")
    template = relationship("ScoringTemplate", back_populates="calls")
    evaluation_result = relationship(
        "EvaluationResult", back_populates="call", uselist=False
    )


class EvaluationResult(Base):
    __tablename__ = "evaluation_results"

    result_id = Column(Integer, primary_key=True, index=True)
    call_id = Column(Integer, ForeignKey("calls.call_id"), unique=True)
    overall_score = Column(Float, nullable=True)
    summary = Column(String, nullable=True)
    compliance_flags = Column(JSON, nullable=True)
    full_json_output = Column(JSON, nullable=True)

    call = relationship("Call", back_populates="evaluation_result")


class AuditLog(Base):
    __tablename__ = "audit_logs"

    log_id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    action_type = Column(String(100))
    resource_id = Column(String(100))
    ip_address = Column(String(45))
    user_agent = Column(String(255))
    timestamp = Column(DateTime, default=datetime.utcnow)
