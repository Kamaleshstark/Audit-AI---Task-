
import os
import sys

os.environ.setdefault("DATABASE_URL", "sqlite:///./auditai.db")
os.environ.setdefault("USE_LOCAL_STORAGE", "true")

from app.database import SessionLocal, engine
from app import models
from app.database import Base
from app import auth

Base.metadata.create_all(bind=engine)


def init_db():
    db = SessionLocal()
    try:
        users = [
            dict(email="agent@example.com",   password="password", role=models.UserRole.agent,   department="Sales"),
            dict(email="manager@example.com",  password="password", role=models.UserRole.manager,  department="Sales"),
            dict(email="cxo@example.com",      password="password", role=models.UserRole.cxo,      department="Executive"),
            dict(email="admin@example.com",    password="password", role=models.UserRole.admin,    department="IT"),
        ]
        for u in users:
            if not db.query(models.User).filter_by(email=u["email"]).first():
                db.add(models.User(
                    email=u["email"],
                    password_hash=auth.get_password_hash(u["password"]),
                    role=u["role"],
                    department=u["department"],
                ))
                print(f"  Created user : {u['email']}")
            else:
                print(f"  Exists       : {u['email']}")

        templates = [
            dict(
                name="Sales - Cold Call",
                system_prompt="You are a QA auditor for sales calls. Output JSON only.",
                json_schema={"type": "object", "properties": {
                    "overall_score": {"type": "number"},
                    "summary": {"type": "string"},
                    "compliance_flags": {"type": "object"},
                }},
            ),
            dict(
                name="Support - General Inquiry",
                system_prompt="You are a QA auditor for support calls. Output JSON only.",
                json_schema={"type": "object", "properties": {
                    "overall_score": {"type": "number"},
                    "summary": {"type": "string"},
                    "compliance_flags": {"type": "object"},
                }},
            ),
            dict(
                name="Collections - Payment Reminder",
                system_prompt="You are a QA auditor for collections calls. Output JSON only.",
                json_schema={"type": "object", "properties": {
                    "overall_score": {"type": "number"},
                    "summary": {"type": "string"},
                    "compliance_flags": {"type": "object"},
                }},
            ),
        ]
        for t in templates:
            if not db.query(models.ScoringTemplate).filter_by(name=t["name"]).first():
                db.add(models.ScoringTemplate(**t))
                print(f"  Created template: {t['name']}")
            else:
                print(f"  Exists template : {t['name']}")

        db.commit()
        print()
        print("[OK] Database ready!")
        print()
        print("  Login credentials:")
        print("    agent@example.com   / password  (Agent)")
        print("    manager@example.com / password  (Manager)")
        print("    cxo@example.com     / password  (CXO)")
    except Exception as e:
        db.rollback()
        print(f"[ERROR] {e}")
        sys.exit(1)
    finally:
        db.close()


if __name__ == "__main__":
    init_db()
