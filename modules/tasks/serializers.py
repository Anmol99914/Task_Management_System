from rest_framework import serializers

from .models import Task
from modules.attachments.serializers import AttachmentSerializer
from modules.categories.serializers import CategorySerializer



class TaskSerializer(serializers.ModelSerializer):
    category_detail = CategorySerializer(source="category", read_only=True)
    attachments = AttachmentSerializer(many=True, read_only=True)

    class Meta:
        model = Task
        fields = [
            "id",
            "title",
            "description",
            "priority",
            "status",
            "created_at",
            "updated_at",
            "category",
            "category_detail",
            "attachments",
        ]
        read_only_fields = ["id", "created_at", "updated_at"]