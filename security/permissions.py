from rest_framework.permissions import BasePermission

class IsUser(BasePermission):
    """
    Chỉ cho user có role = USER
    """
    def has_permission(self, request, view):
        return (
            request.user.is_authenticated
            and request.user.role == 'USER'
        )


class IsAdmin(BasePermission):
    """
    Chỉ cho user có role = ADMIN
    """
    def has_permission(self, request, view):
        return (
            request.user.is_authenticated
            and request.user.role == 'ADMIN'
        )
