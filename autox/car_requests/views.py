
from django.db import transaction
from django.shortcuts import get_object_or_404

from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import CarRequest
from .serializers import CarRequestSerializer
from showrooms.models import Showroom


def get_membership(user, showroom):
    return user.memberships.filter(
        showroom=showroom,
        is_active=True,
        showroom__is_active=True,
    ).first()


def can_manage_car_requests(membership):
    return membership and membership.role in ["OWNER", "MANAGER"]


class CarRequestListView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        requests = CarRequest.objects.filter(
            showroom__memberships__user=request.user,
            showroom__memberships__is_active=True,
            showroom__is_active=True,
        ).select_related("customer", "showroom")

        serializer = CarRequestSerializer(requests, many=True)
        return Response(serializer.data)


class CarRequestCreateView(APIView):
    permission_classes = [IsAuthenticated]

    @transaction.atomic
    def post(self, request):
        showroom_id = request.data.get("showroom_id")

        if not showroom_id:
            return Response(
                {"showroom_id": "This field is required."},
                status=status.HTTP_400_BAD_REQUEST,
            )

        showroom = get_object_or_404(
            Showroom,
            id=showroom_id,
            is_active=True,
        )

        membership = get_membership(request.user, showroom)

        if not membership:
            return Response(
                {"detail": "You do not have access to this showroom."},
                status=status.HTTP_403_FORBIDDEN,
            )

        if not can_manage_car_requests(membership):
            return Response(
                {"detail": "You do not have permission to create car requests."},
                status=status.HTTP_403_FORBIDDEN,
            )

        serializer = CarRequestSerializer(data=request.data)

        if serializer.is_valid():
            car_request = serializer.save(showroom=showroom)
            return Response(
                CarRequestSerializer(car_request).data,
                status=status.HTTP_201_CREATED,
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST,
        )


class CarRequestDetailView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, request_id):
        car_request = get_object_or_404(
            CarRequest.objects.filter(
                showroom__memberships__user=request.user,
                showroom__memberships__is_active=True,
                showroom__is_active=True,
            ),
            id=request_id,
        )

        return Response(CarRequestSerializer(car_request).data)


class CarRequestUpdateView(APIView):
    permission_classes = [IsAuthenticated]

    def patch(self, request, request_id):
        car_request = get_object_or_404(
            CarRequest.objects.filter(
                showroom__memberships__user=request.user,
                showroom__memberships__is_active=True,
                showroom__is_active=True,
            ),
            id=request_id,
        )

        membership = get_membership(request.user, car_request.showroom)

        if not can_manage_car_requests(membership):
            return Response(
                {"detail": "You do not have permission to update car requests."},
                status=status.HTTP_403_FORBIDDEN,
            )

        if "showroom_id" in request.data:
            return Response(
                {"showroom_id": "Car request showroom cannot be changed."},
                status=status.HTTP_400_BAD_REQUEST,
            )

        serializer = CarRequestSerializer(
            car_request,
            data=request.data,
            partial=True,
        )

        if serializer.is_valid():
            car_request = serializer.save()
            return Response(CarRequestSerializer(car_request).data)

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST,
        )


class CarRequestCancelView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request, request_id):
        car_request = get_object_or_404(
            CarRequest.objects.filter(
                showroom__memberships__user=request.user,
                showroom__memberships__is_active=True,
                showroom__is_active=True,
            ),
            id=request_id,
        )

        membership = get_membership(request.user, car_request.showroom)

        if not can_manage_car_requests(membership):
            return Response(
                {"detail": "You do not have permission to cancel car requests."},
                status=status.HTTP_403_FORBIDDEN,
            )

        if car_request.status in ["COMPLETED", "CANCELLED"]:
            return Response(
                {"detail": "This request cannot be cancelled in its current status."},
                status=status.HTTP_400_BAD_REQUEST,
            )

        car_request.status = CarRequest.Status.CANCELLED
        car_request.save(update_fields=["status", "updated_at"])

        return Response({
            "detail": "Car request cancelled successfully.",
            "id": car_request.id,
            "status": car_request.status,
        })
