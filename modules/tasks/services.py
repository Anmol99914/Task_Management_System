from typing import Optional

from core.config_manager import ConfigManager
from core.interfaces import BaseRepository

from .exceptions import InvalidTaskOperationError, TaskNotFoundError
from .models import Task


class TaskService:
    """Business rules for tasks. Knows nothing about HTTP or the ORM."""

    def __init__(
        self, repository: BaseRepository, config: Optional[ConfigManager] = None
    ):
        self.repository = repository
        self.config = config or ConfigManager()

    def list_tasks(self):
        return self.repository.get_all()

    def get_task(self, task_id):
        task = self.repository.get_by_id(task_id)
        if task is None:
            raise TaskNotFoundError(f"Task {task_id} not found.")
        return task

    def create_task(self, **data):
        self._validate_content(data)
        return self.repository.create(**data)

    def update_task(self, task_id, **data):
        task = self.get_task(task_id)
        self._validate_content(data)

        # Business rule: a completed task cannot go back to pending
        if (
            task.status == Task.Status.COMPLETED
            and data.get("status") == Task.Status.PENDING
        ):
            raise InvalidTaskOperationError(
                "A completed task cannot be moved back to pending."
            )

        return self.repository.update(task, **data)

    def delete_task(self, task_id):
        task = self.get_task(task_id)
        self.repository.delete(task)

    def _validate_content(self, data):
        """Config-driven rules, read from the Singleton."""
        title = data.get("title")
        if title is not None and len(title.strip()) < self.config.min_title_length:
            raise InvalidTaskOperationError(
                f"Title must be at least {self.config.min_title_length} characters."
            )

        description = data.get("description")
        if (
            description is not None
            and len(description) > self.config.max_description_length
        ):
            raise InvalidTaskOperationError(
                f"Description cannot exceed {self.config.max_description_length} characters."
            )