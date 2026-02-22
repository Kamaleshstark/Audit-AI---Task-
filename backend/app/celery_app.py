"""
Celery is only used in the Docker/production setup.
In local dev mode (use_local_storage=True) tasks run synchronously,
so this module is imported but never exercised.
"""
try:
    from celery import Celery
    from .config import settings

    celery_app = Celery(
        "auditai",
        broker=settings.redis_url,
        backend=settings.redis_url,
    )
    celery_app.conf.update(
        task_acks_late=True,
        worker_max_tasks_per_child=100,
        task_serializer="json",
        result_serializer="json",
        accept_content=["json"],
    )
except Exception:
    # Gracefully skip if Celery / Redis is not installed locally
    celery_app = None  # type: ignore
