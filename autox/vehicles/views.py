from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import Vehicle
from .serializers import VehicleSerializer
from showrooms.models import Showroom
from showrooms.permissions import IsShowroomManager, IsShowroomOwner


class VehicleListView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        vehicles = Vehicle.objects.filter(
            showroom__memberships__user=request.user,
            showroom__memberships__is_active=True,
        ).select_related("showroom")

        data = []

        for vehicle in vehicles:
            data.append({
                "id": vehicle.id,
                "showroom_id": vehicle.showroom.id,
                "brand": vehicle.brand,
                "model": vehicle.model,
                "year": vehicle.year,
                "price": vehicle.price,
                "mileage": vehicle.mileage,
                "fuel_type": vehicle.fuel_type,
                "transmission": vehicle.transmission,
                "color": vehicle.color,
                "status": vehicle.status,
            })

        return Response(data)


class VehicleCreateView(APIView):
    permission_classes = [
        IsAuthenticated,
    ]

    def post(self, request):
        showroom_id = request.data.get("showroom_id")

        if not showroom_id:
            return Response(
                {"detail": "showroom_id is required."},
                status=400,
            )

        try:
            showroom = Showroom.objects.get(
                id=showroom_id,
                memberships__user=request.user,
                memberships__is_active=True,
            )
        except Showroom.DoesNotExist:
            return Response(
                {"detail": "You do not have access to this showroom."},
                status=403,
            )

        # Check that the user is OWNER or MANAGER
        is_manager = request.user.memberships.filter(
            showroom=showroom,
            is_active=True,
            role__in=[
                "OWNER",
                "MANAGER",
            ],
        ).exists()

        if not is_manager:
            return Response(
                {"detail": "You do not have permission to create vehicles."},
                status=403,
            )

        serializer = VehicleSerializer(
            data=request.data
        )

        if serializer.is_valid():
            vehicle = serializer.save(
                showroom=showroom
            )

            return Response(
                VehicleSerializer(vehicle).data,
                status=201,
            )

        return Response(
            serializer.errors,
            status=400,
        )


class VehicleDetailView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, vehicle_id):
        try:
            vehicle = Vehicle.objects.select_related(
                "showroom"
            ).get(
                id=vehicle_id,
                showroom__memberships__user=request.user,
                showroom__memberships__is_active=True,
            )
        except Vehicle.DoesNotExist:
            return Response(
                {"detail": "Vehicle not found."},
                status=404,
            )

        return Response({
            "id": vehicle.id,
            "showroom_id": vehicle.showroom.id,
            "brand": vehicle.brand,
            "model": vehicle.model,
            "year": vehicle.year,
            "price": vehicle.price,
            "mileage": vehicle.mileage,
            "fuel_type": vehicle.fuel_type,
            "transmission": vehicle.transmission,
            "color": vehicle.color,
            "description": vehicle.description,
            "status": vehicle.status,
        })


class VehicleUpdateView(APIView):
    permission_classes = [
        IsAuthenticated,
        IsShowroomManager,
    ]

    def patch(self, request, vehicle_id):
        try:
            vehicle = Vehicle.objects.select_related(
                "showroom"
            ).get(
                id=vehicle_id,
                showroom__memberships__user=request.user,
                showroom__memberships__is_active=True,
            )
        except Vehicle.DoesNotExist:
            return Response(
                {"detail": "Vehicle not found."},
                status=404,
            )

        self.check_object_permissions(
            request,
            vehicle,
        )

        serializer = VehicleSerializer(
            vehicle,
            data=request.data,
            partial=True,
        )

        if serializer.is_valid():
            vehicle = serializer.save()

            return Response(
                VehicleSerializer(vehicle).data
            )

        return Response(
            serializer.errors,
            status=400,
        )


class VehicleDeleteView(APIView):
    permission_classes = [
        IsAuthenticated,
        IsShowroomOwner,
    ]

    def delete(self, request, vehicle_id):
        try:
            vehicle = Vehicle.objects.select_related(
                "showroom"
            ).get(
                id=vehicle_id,
                showroom__memberships__user=request.user,
                showroom__memberships__is_active=True,
            )
        except Vehicle.DoesNotExist:
            return Response(
                {"detail": "Vehicle not found."},
                status=404,
            )

        self.check_object_permissions(
            request,
            vehicle,
        )

        vehicle.delete()

        return Response(
            {"detail": "Vehicle deleted successfully."},
            status=204,
        )