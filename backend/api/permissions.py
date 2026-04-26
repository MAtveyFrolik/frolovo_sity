from rest_framework import permissions


class IsAdminOrModerator(permissions.BasePermission):
    """Allow access only to admin or moderator users."""

    def has_permission(self, request, view):
        if not request.user or not request.user.is_authenticated:
            return False
        return request.user.role in ('admin', 'moderator') or request.user.is_staff


class IsOwnerOrAdmin(permissions.BasePermission):
    """Allow access to object owner, admin, or moderator."""

    def has_object_permission(self, request, view, obj):
        if request.user.role in ('admin', 'moderator') or request.user.is_staff:
            return True
        if hasattr(obj, 'user'):
            return obj.user == request.user
        return False


class IsOwner(permissions.BasePermission):
    """Allow access only to the object owner."""

    def has_object_permission(self, request, view, obj):
        if hasattr(obj, 'user'):
            return obj.user == request.user
        return False


class CanCreateAppeal(permissions.BasePermission):
    """Anyone can create an appeal (guests and authenticated users)."""

    def has_permission(self, request, view):
        return True


class CanModifyAppeal(permissions.BasePermission):
    """
    Owner can edit/withdraw appeal only if status allows it.
    Admin can do anything.
    """

    def has_object_permission(self, request, view, obj):
        if request.user.is_staff or request.user.role in ('admin', 'moderator'):
            return True
        if obj.user == request.user:
            return obj.can_be_edited
        return False
