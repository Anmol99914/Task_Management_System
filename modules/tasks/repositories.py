from .models import Task
from core.interfaces import BaseRepository


class TaskRepository(BaseRepository):
    """The only place in the module that talks to the database."""
    # ... the five methods stay exactly as they were
    def get_all(self):
        return Task.objects.all()

    def get_by_id(self, task_id):
        return Task.objects.filter(pk=task_id).first()

    def create(self, **data):
        return Task.objects.create(**data)

    def update(self, task, **data):
        for field, value in data.items():
            setattr(task, field, value)
        # Only write the changed columns (plus the auto timestamp)
        task.save(update_fields=[*data.keys(), "updated_at"])
        return task

    def delete(self, task):
        task.delete()