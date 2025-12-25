from rest_framework.permissions import BasePermission


class IsAttachmentOwner(BasePermission):
    def has_object_permission(self, request, view, obj):
        return obj.uploaded_by == request.user
