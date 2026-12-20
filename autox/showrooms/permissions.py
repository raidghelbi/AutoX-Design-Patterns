from rest_framework.permissions import BasePermission

from .models import Membership


class IsShowroomMember(BasePermission):
    """
    Allows access only to active members of a showroom.
    """

    def has_permission(self, request, view):
        showroom_id = (
            request.data.get("showroom_id")
            or request.query_params.get("showroom_id")
            or getattr(view, "showroom_id", None)
        )

        if not showroom_id:
            return False

        return Membership.objects.filter(
            user=request.user,
            showroom_id=showroom_id,
            is_active=True,
        ).exists()


class IsShowroomOwner(BasePermission):
    """
    Allows access only to active showroom owners.
    """

    def has_object_permission(self, request, view, obj):
        return Membership.objects.filter(
            user=request.user,
            showroom=obj.showroom,
            is_active=True,
            role=Membership.Role.OWNER,
        ).exists()


class IsShowroomManager(BasePermission):
    """
    Allows access to showroom owners and managers.
    """

    def has_object_permission(self, request, view, obj):
        return Membership.objects.filter(
            user=request.user,
            showroom=obj.showroom,
            is_active=True,
            role__in=[
                Membership.Role.OWNER,
                Membership.Role.MANAGER,
            ],
        ).exists()


class CanManageSales(BasePermission):
    """
    Allows owners and managers to manage sales.
    """

    def has_object_permission(self, request, view, obj):
        return Membership.objects.filter(
            user=request.user,
            showroom=obj.showroom,
            is_active=True,
            role__in=[
                Membership.Role.OWNER,
                Membership.Role.MANAGER,
            ],
        ).exists()