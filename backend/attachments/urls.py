from django.urls import path
from .views import (
    TaskAttachmentListCreateView,
    AttachmentDeleteView
)

urlpatterns = [
    path(
        'tasks/<int:task_id>/attachments/',
        TaskAttachmentListCreateView.as_view()
    ),
    path(
        'attachments/<int:attachment_id>/',
        AttachmentDeleteView.as_view()
    ),
]
