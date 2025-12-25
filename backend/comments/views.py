from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status, permissions

from .models import Comment
from .serializers import CommentSerializer
from .permissions import IsCommentOwner
from tasks.models import Task


class TaskCommentListCreateView(APIView):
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

        comments = task.comments.all()
        serializer = CommentSerializer(comments, many=True)
        return Response(serializer.data)

    def post(self, request, task_id):
        task = self.get_task(task_id, request.user)
        if not task:
            return Response(
                {"detail": "Task not found"},
                status=status.HTTP_404_NOT_FOUND
            )

        serializer = CommentSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save(
                task=task,
                user=request.user
            )
            return Response(serializer.data, status=status.HTTP_201_CREATED)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class CommentDetailView(APIView):
    permission_classes = [permissions.IsAuthenticated, IsCommentOwner]

    def get_object(self, comment_id):
        try:
            return Comment.objects.get(id=comment_id)
        except Comment.DoesNotExist:
            return None

    def put(self, request, comment_id):
        comment = self.get_object(comment_id)
        if not comment:
            return Response(
                {"detail": "Comment not found"},
                status=status.HTTP_404_NOT_FOUND
            )

        self.check_object_permissions(request, comment)

        serializer = CommentSerializer(
            comment,
            data=request.data,
            partial=True
        )
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, comment_id):
        comment = self.get_object(comment_id)
        if not comment:
            return Response(
                {"detail": "Comment not found"},
                status=status.HTTP_404_NOT_FOUND
            )

        self.check_object_permissions(request, comment)
        comment.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
