from django.urls import path
from .views import TaskCommentListCreateView, CommentDetailView

urlpatterns = [
    path(
        'tasks/<int:task_id>/comments/',
        TaskCommentListCreateView.as_view(),
        name='task-comments'
    ),
    path(
        'comments/<int:comment_id>/',
        CommentDetailView.as_view(),
        name='comment-detail'
    ),
]
