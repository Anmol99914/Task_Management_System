from rest_framework import serializers

from .models import Attachment


class AttachmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Attachment
        fields = ["id", "task", "file", "original_name", "content_type", "size", "uploaded_at"]
        read_only_fields = fields

class AttachmentUploadSerializer(serializers.Serializer):
    file = serializers.FileField()