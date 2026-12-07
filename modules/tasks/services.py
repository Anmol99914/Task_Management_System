from .exceptions import InvalidTaskOperationError, TaskNotFoundError
from .models import Task
from .repositories import TaskRepository


class TaskService:
    """Business rules for tasks. Knows nothing about HTTP."""

    def __init__(self, repository=None):
        self.repository = repository or TaskRepository()

    def list_tasks(self):
        return self.repository.get_all()

    def get_task(self, task_id):
        task = self.repository.get_by_id(task_id)
        if task is None:
            raise TaskNotFoundError(f"Task {task_id} not found.")
        return task

    def create_task(self, **data):
        return self.repository.create(**data)

    def update_task(self, task_id, **data):
        task = self.get_task(task_id)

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