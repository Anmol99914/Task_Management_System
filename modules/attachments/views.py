from rest_framework import status
from rest_framework.parsers import FormParser, MultiPartParser
from rest_framework.response import Response
from rest_framework.views import APIView

from .repositories import AttachmentRepository
from .serializers import AttachmentSerializer, AttachmentUploadSerializer
from .models import Attachment
from .services import (
    AttachmentNotFound,
    AttachmentService,
    FileTooLarge,
    TaskNotFound,
    UnsupportedFileType,
)

from rest_framework.generics import GenericAPIView

service = AttachmentService(AttachmentRepository())


class TaskAttachmentsView(GenericAPIView):
    queryset = Attachment.objects.none()
    serializer_class = AttachmentUploadSerializer
    parser_classes = [MultiPartParser, FormParser]

    def get(self, request, task_id):
        try:
            attachments = service.list_attachments(task_id)
        except TaskNotFound as exc:
            return Response({"detail": str(exc)}, status=status.HTTP_404_NOT_FOUND)
        data = AttachmentSerializer(attachments, many=True, context={"request": request}).data
        return Response(data)

    def post(self, request, task_id):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)  # missing file -> 400
        uploaded = serializer.validated_data["file"]
        try:
            attachment = service.upload(task_id, uploaded)
        except TaskNotFound as exc:
            return Response({"detail": str(exc)}, status=status.HTTP_404_NOT_FOUND)
        except FileTooLarge as exc:
            return Response({"detail": str(exc)}, status=status.HTTP_413_REQUEST_ENTITY_TOO_LARGE)
        except UnsupportedFileType as exc:
            return Response({"detail": str(exc)}, status=status.HTTP_415_UNSUPPORTED_MEDIA_TYPE)
        data = AttachmentSerializer(attachment, context={"request": request}).data
        return Response(data, status=status.HTTP_201_CREATED)

class AttachmentDetailView(APIView):
    def delete(self, request, pk):
        try:
            service.delete(pk)
        except AttachmentNotFound as exc:
            return Response({"detail": str(exc)}, status=status.HTTP_404_NOT_FOUND)
        return Response(status=status.HTTP_204_NO_CONTENT)