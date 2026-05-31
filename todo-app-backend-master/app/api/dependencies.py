from fastapi import Depends
from sqlalchemy.orm import Session

from app.cache.redis_backend import RedisCacheBackend
from app.core.config import get_settings
from app.db.session import get_db
from app.services.category import CategoryService
from app.services.task import TaskService


def get_cache() -> RedisCacheBackend:
    settings = get_settings()
    return RedisCacheBackend(redis_url=settings.redis_url, ttl_seconds=settings.cache_ttl_seconds)


def get_task_service(db: Session = Depends(get_db), cache: RedisCacheBackend = Depends(get_cache)) -> TaskService:
    return TaskService(db, cache)


def get_category_service(db: Session = Depends(get_db)) -> CategoryService:
    return CategoryService(db)
