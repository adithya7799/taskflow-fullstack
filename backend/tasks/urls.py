from django.urls import path
from rest_framework.routers import DefaultRouter

from .views import TaskViewSet, ProjectTaskListCreateView
from .views import RestoreTaskView

from .views import (
    RestoreTaskView,
    BulkTaskDeleteView,
    BulkTaskStatusUpdateView
)



# Router for normal /api/tasks/ CRUD
router = DefaultRouter()
router.register(r'tasks', TaskViewSet, basename='tasks')


# Nested route: /api/projects/<project_id>/tasks/
urlpatterns = [
    path(
        'projects/<int:project_id>/tasks/',
        ProjectTaskListCreateView.as_view(),
        name='project-tasks'
    ),
    path(
    'tasks/<int:task_id>/restore/',
    RestoreTaskView.as_view(),
    name='restore-task'
    ),
    path('tasks/bulk-delete/', BulkTaskDeleteView.as_view()),
    path('tasks/bulk-update-status/', BulkTaskStatusUpdateView.as_view()),


]

# Add router URLs
urlpatterns += router.urls
