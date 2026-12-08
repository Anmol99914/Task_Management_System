from modules.tasks.models import Task

from .models import Attachment


class AttachmentRepository:
    def task_exists(self, task_id):
        return Task.objects.filter(pk=task_id).exists()

    def list_for_task(self, task_id):
        return Attachment.objects.filter(task_id=task_id)

    def get_by_id(self, pk):
        return Attachment.objects.filter(pk=pk).first()

    def create(self, **data):
        return Attachment.objects.create(**data)

    def delete(self, attachment):
        attachment.file.delete(save=False)  # remove the file from disk too
        attachment.delete()