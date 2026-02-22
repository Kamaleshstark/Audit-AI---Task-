from pathlib import Path
from typing import BinaryIO

from .config import settings

# Local storage (no Docker/MinIO needed)
_local_uploads = Path(settings.local_storage_path)


def _ensure_local_dir() -> None:
    _local_uploads.mkdir(parents=True, exist_ok=True)


def upload_fileobj(file_obj: BinaryIO, object_name: str, length: int) -> str:
    if settings.use_local_storage:
        _ensure_local_dir()
        # object_name may contain path like "1/uuid_filename.wav"
        path = _local_uploads / object_name.replace("\\", "/")
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(file_obj.read(length))
        return object_name
    # MinIO path (Docker)
    from minio import Minio
    endpoint = settings.minio_endpoint.replace("http://", "").replace("https://", "")
    secure = settings.minio_endpoint.startswith("https://")
    client = Minio(
        endpoint,
        access_key=settings.minio_access_key,
        secret_key=settings.minio_secret_key,
        secure=secure,
    )
    if not client.bucket_exists(settings.minio_bucket):
        client.make_bucket(settings.minio_bucket)
    file_obj.seek(0)
    client.put_object(
        settings.minio_bucket,
        object_name,
        data=file_obj,
        length=length,
        content_type="audio/wav",
    )
    return object_name

