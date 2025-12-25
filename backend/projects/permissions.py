from rest_framework.permissions import BasePermission


class IsProjectOwner(BasePermission):
    """
    Allow access only to project owner
    """

    def has_object_permission(self, request, view, obj):
        return obj.owner == request.user
