from django.urls import path

from .views import AttachmentDetailView, TaskAttachmentsView

urlpatterns = [
    path("tasks/<int:task_id>/attachments/", TaskAttachmentsView.as_view(), name="task-attachments"),
    path("attachments/<int:pk>/", AttachmentDetailView.as_view(), name="attachment-detail"),
]