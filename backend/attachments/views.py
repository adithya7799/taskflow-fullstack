from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status, permissions

from .models import Attachment
from .serializers import AttachmentSerializer
from .permissions import IsAttachmentOwner
from tasks.models import Task


class TaskAttachmentListCreateView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def get_task(self, task_id, user):
        return Task.objects.filter(
            id=task_id,
            created_by=user
        ).first()

    def get(self, request, task_id):
        task = self.get_task(task_id, request.user)
        if not task:
            return Response(
                {"detail": "Task not found"},
                status=status.HTTP_404_NOT_FOUND
            )

        serializer = AttachmentSerializer(
            task.attachments.all(),
            many=True
        )
        return Response(serializer.data)

    def post(self, request, task_id):
        task = self.get_task(task_id, request.user)
        if not task:
            return Response(
                {"detail": "Task not found"},
                status=status.HTTP_404_NOT_FOUND
            )

        serializer = AttachmentSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save(
                task=task,
                uploaded_by=request.user
            )
            return Response(
                serializer.data,
                status=status.HTTP_201_CREATED
            )

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class AttachmentDeleteView(APIView):
    permission_classes = [permissions.IsAuthenticated, IsAttachmentOwner]

    def delete(self, request, attachment_id):
        try:
            attachment = Attachment.objects.get(id=attachment_id)
        except Attachment.DoesNotExist:
            return Response(
                {"detail": "Attachment not found"},
                status=status.HTTP_404_NOT_FOUND
            )

        self.check_object_permissions(request, attachment)
        attachment.file.delete()
        attachment.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
