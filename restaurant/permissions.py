from rest_framework import permissions


class IsAdminOrReadOnly(permissions.BasePermission):
    """
    Custom permission allowing unauthenticated read-only access,
    and requiring authentication for write operations.
    """
    def has_permission(self, request, view):
        if request.method in permissions.SAFE_METHODS:
            return True
        return bool(request.user and request.user.is_authenticated)


class IsAuthenticatedUser(permissions.BasePermission):
    """
    Custom permission enforcing authentication for all access methods.
    """
    def has_permission(self, request, view):
        return bool(request.user and request.user.is_authenticated)
