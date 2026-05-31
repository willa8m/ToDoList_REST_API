from sqlalchemy.orm import Session

from app.cache.redis_backend import RedisCacheBackend
from app.repositories.task import TaskRepository
from app.schemas.task import TaskCreate, TaskRead, TaskUpdate


class TaskNotFoundError(Exception):
    pass


class TaskService:
    """Ключевые операции с задачами, включая бизнес-логику, валидацию и кэширование"""

    CACHE_KEY = "cache:tasks:list"

    def __init__(self, db: Session, cache: RedisCacheBackend):
        self.db = db
        self.cache = cache
        self.repository = TaskRepository(db)

    def list_tasks(self) -> list[TaskRead]:
        # Step 1: Check cache
        cached_tasks = self.cache.get(self.CACHE_KEY)
        if cached_tasks is not None:
            return [TaskRead.model_validate(task) for task in cached_tasks]

        # Step 2: Get from database
        tasks = self.repository.get_all()
        tasks_read = [TaskRead.model_validate(task) for task in tasks]

        # Step 3: Save to cache
        tasks_for_cache = [task.model_dump() for task in tasks_read]
        self.cache.set(self.CACHE_KEY, tasks_for_cache)

        return tasks_read

    def create_task(self, payload: TaskCreate) -> TaskRead:
        # Invalidate cache before creating
        self.cache.delete(self.CACHE_KEY)

        task = self.repository.create(title=payload.title)
        self.db.commit()
        self.db.refresh(task)
        return TaskRead.model_validate(task)

    def update_task(self, task_id: str, payload: TaskUpdate) -> TaskRead:
        # Invalidate cache before updating
        self.cache.delete(self.CACHE_KEY)

        task = self.repository.get_by_id(task_id)
        if task is None:
            raise TaskNotFoundError

        if payload.title is not None:
            task.title = payload.title
        if payload.completed is not None:
            task.completed = payload.completed

        self.db.commit()
        self.db.refresh(task)
        return TaskRead.model_validate(task)

    def delete_task(self, task_id: str) -> None:
        # Invalidate cache before deleting
        self.cache.delete(self.CACHE_KEY)

        task = self.repository.get_by_id(task_id)
        if task is None:
            raise TaskNotFoundError

        self.repository.delete(task)
        self.db.commit()
