from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, DeclarativeBase

from .config import settings

# SQLite needs check_same_thread=False; Postgres uses pool_pre_ping
_connect_args = {}
_engine_kw = {}
if settings.database_url.startswith("sqlite"):
    _connect_args = {"check_same_thread": False}
else:
    _engine_kw = {"pool_pre_ping": True}

engine = create_engine(
    settings.database_url,
    connect_args=_connect_args,
    **_engine_kw,
)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


class Base(DeclarativeBase):
    pass


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

