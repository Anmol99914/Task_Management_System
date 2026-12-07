class TaskNotFoundError(Exception):
    """Raised when a task does not exist."""


class InvalidTaskOperationError(Exception):
    """Raised when a business rule is violated."""