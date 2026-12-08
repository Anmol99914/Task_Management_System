from .repositories import AttachmentRepository

MAX_SIZE = 5 * 1024 * 1024  # 5 MB
ALLOWED_TYPES = {
    "application/pdf",
    "image/png",
    "image/jpeg",
    "application/vnd.openxmlformats-officedocument.wordprocessingml.document",
    "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
    "application/zip",
}


class TaskNotFound(Exception):
    pass


class AttachmentNotFound(Exception):
    pass


class FileTooLarge(Exception):
    pass


class UnsupportedFileType(Exception):
    pass


class AttachmentService:
    def __init__(self, repository=None):
        self.repository = repository or AttachmentRepository()

    def list_attachments(self, task_id):
        if not self.repository.task_exists(task_id):
            raise TaskNotFound(f"Task {task_id} not found")
        return self.repository.list_for_task(task_id)

    def upload(self, task_id, uploaded_file):
        if not self.repository.task_exists(task_id):
            raise TaskNotFound(f"Task {task_id} not found")
        if uploaded_file.size > MAX_SIZE:
            raise FileTooLarge("File exceeds the 5 MB limit")
        if uploaded_file.content_type not in ALLOWED_TYPES:
            raise UnsupportedFileType(
                f"Type {uploaded_file.content_type} is not allowed"
            )
        return self.repository.create(
            task_id=task_id,
            file=uploaded_file,
            original_name=uploaded_file.name,
            content_type=uploaded_file.content_type,
            size=uploaded_file.size,
        )

    def delete(self, pk):
        attachment = self.repository.get_by_id(pk)
        if attachment is None:
            raise AttachmentNotFound(f"Attachment {pk} not found")
        self.repository.delete(attachment)