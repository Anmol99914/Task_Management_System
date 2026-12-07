from functools import wraps

from rest_framework import status, viewsets
from rest_framework.response import Response

from .exceptions import InvalidTaskOperationError, TaskNotFoundError
from .serializers import TaskSerializer
from .services import TaskService

from .repositories import TaskRepository


def handle_task_errors(func):
    """Translate domain exceptions into HTTP responses (written once)."""

    @wraps(func)
    def wrapper(self, request, *args, **kwargs):
        try:
            return func(self, request, *args, **kwargs)
        except TaskNotFoundError as exc:
            return Response({"detail": str(exc)}, status=status.HTTP_404_NOT_FOUND)
        except InvalidTaskOperationError as exc:
            return Response({"detail": str(exc)}, status=status.HTTP_400_BAD_REQUEST)

    return wrapper


class TaskViewSet(viewsets.ViewSet):
    lookup_value_regex = "[0-9]+"
    serializer_class = TaskSerializer  # lets the browsable API render a form
    service = TaskService(repository=TaskRepository())

    def list(self, request):
        tasks = self.service.list_tasks()
        return Response(TaskSerializer(tasks, many=True).data)

    def create(self, request):
        serializer = TaskSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        task = self.service.create_task(**serializer.validated_data)
        return Response(TaskSerializer(task).data, status=status.HTTP_201_CREATED)

    @handle_task_errors
    def retrieve(self, request, pk=None):
        task = self.service.get_task(pk)
        return Response(TaskSerializer(task).data)

    @handle_task_errors
    def update(self, request, pk=None):
        return self._update(request, pk, partial=False)

    @handle_task_errors
    def partial_update(self, request, pk=None):
        return self._update(request, pk, partial=True)

    @handle_task_errors
    def destroy(self, request, pk=None):
        self.service.delete_task(pk)
        return Response(status=status.HTTP_204_NO_CONTENT)

    def _update(self, request, pk, partial):
        serializer = TaskSerializer(data=request.data, partial=partial)
        serializer.is_valid(raise_exception=True)
        task = self.service.update_task(pk, **serializer.validated_data)
        return Response(TaskSerializer(task).data)