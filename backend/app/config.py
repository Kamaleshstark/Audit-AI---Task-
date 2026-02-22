from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    database_url: str = "sqlite:///./auditai.db"
    redis_url: str = "redis://localhost:6379/0"

    minio_endpoint: str = "http://localhost:9000"
    minio_access_key: str = "auditai"
    minio_secret_key: str = "auditai_secret"
    minio_bucket: str = "call-recordings"

    # When True, store uploads locally instead of MinIO (for local dev without Docker)
    use_local_storage: bool = True
    local_storage_path: str = "uploads"

    jwt_secret: str = "supersecret"
    jwt_algorithm: str = "HS256"
    access_token_expire_minutes: int = 60 * 12

    class Config:
        env_prefix = ""
        case_sensitive = False
        extra = "ignore"


settings = Settings()

