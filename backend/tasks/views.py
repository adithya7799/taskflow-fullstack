from rest_framework import viewsets, permissions, status
from rest_framework.views import APIView
from rest_framework.response import Response

from .models import Task
from .serializers import TaskSerializer
from projects.models import Project

from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter

from .permissions import IsTaskOwner

from django.utils import timezone
from rest_framework.permissions import IsAuthenticated
# ================================
# Normal Task CRUD
# /api/tasks/
# ================================
class TaskViewSet(viewsets.ModelViewSet):
    serializer_class = TaskSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        # User can see only their own tasks
        return Task.objects.filter(created_by=self.request.user)

    def perform_create(self, serializer):
        # Assign logged-in user as task creator
        serializer.save(created_by=self.request.user)

    def destroy(self, request, *args, **kwargs):
        task = self.get_object()
        task.is_deleted = True
        task.deleted_at = timezone.now()
        task.save()

        return Response(
            {"detail": "Task soft deleted"},
            status=status.HTTP_204_NO_CONTENT
        )

class RestoreTaskView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request, task_id):
        task = Task.objects.filter(
            id=task_id,
            created_by=request.user,
            is_deleted=True
        ).first()

        if not task:
            return Response(
                {"detail": "Task not found or not deleted"},
                status=status.HTTP_404_NOT_FOUND
            )

        task.is_deleted = False
        task.deleted_at = None
        task.save()

        return Response(
            {"detail": "Task restored successfully"},
            status=status.HTTP_200_OK
        )


# ==========================================
# Nested CRUD: Tasks under a specific project
# /api/projects/<project_id>/tasks/
# ==========================================
class ProjectTaskListCreateView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def get_project(self, project_id, user):
        """
        Helper method to fetch project
        Ensures project belongs to logged-in user
        """
        return Project.objects.filter(
            id=project_id,
            owner=user
        ).first()

    def get(self, request, project_id):
        project = self.get_project(project_id, request.user)

        if not project:
            return Response(
                {"detail": "Project not found"},
                status=status.HTTP_404_NOT_FOUND
            )

        tasks = project.tasks.all()
        serializer = TaskSerializer(tasks, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)
    def post(self, request, project_id):
        print("REQUEST DATA:", request.data)

    def post(self, request, project_id):
        project = self.get_project(project_id, request.user)

        if not project:
            return Response(
                {"detail": "Project not found"},
                status=status.HTTP_404_NOT_FOUND
            )

        serializer = TaskSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save(
                project=project,
                created_by=request.user
            )
            return Response(
                serializer.data,
                status=status.HTTP_201_CREATED
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

class TaskViewSet(viewsets.ModelViewSet):
    serializer_class = TaskSerializer
    permission_classes = [permissions.IsAuthenticated, IsTaskOwner]

    filter_backends = [DjangoFilterBackend, SearchFilter]
    filterset_fields = ['status', 'priority']
    search_fields = ['title']

    def get_queryset(self):
        return Task.objects.filter(created_by=self.request.user)

    def perform_create(self, serializer):
        serializer.save(created_by=self.request.user)


class BulkTaskDeleteView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        task_ids = request.data.get('task_ids', [])

        if not task_ids:
            return Response(
                {"detail": "task_ids list is required"},
                status=status.HTTP_400_BAD_REQUEST
            )

        tasks = Task.objects.filter(
            id__in=task_ids,
            created_by=request.user,
            is_deleted=False
        )

        count = tasks.update(
            is_deleted=True,
            deleted_at=timezone.now()
        )

        return Response(
            {"detail": f"{count} tasks soft deleted"},
            status=status.HTTP_200_OK
        )

class BulkTaskStatusUpdateView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        task_ids = request.data.get('task_ids', [])
        new_status = request.data.get('status')

        if not task_ids or not new_status:
            return Response(
                {"detail": "task_ids and status are required"},
                status=status.HTTP_400_BAD_REQUEST
            )

        tasks = Task.objects.filter(
            id__in=task_ids,
            created_by=request.user,
            is_deleted=False
        )

        count = tasks.update(status=new_status)

        return Response(
            {"detail": f"{count} tasks updated"},
            status=status.HTTP_200_OK
        )
