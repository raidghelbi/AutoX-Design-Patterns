from django.db import transaction
from django.utils import timezone

from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import Sale
from .serializers import SaleSerializer
from showrooms.models import Showroom
from showrooms.permissions import CanManageSales
from vehicles.models import Vehicle


class SaleListView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        sales = Sale.objects.filter(
            showroom__memberships__user=request.user,
            showroom__memberships__is_active=True,
        ).select_related(
            "showroom",
            "customer",
            "vehicle",
        )

        serializer = SaleSerializer(
            sales,
            many=True,
        )

        return Response(serializer.data)


class SaleDetailView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, sale_id):
        try:
            sale = Sale.objects.select_related(
                "showroom",
                "customer",
                "vehicle",
            ).get(
                id=sale_id,
                showroom__memberships__user=request.user,
                showroom__memberships__is_active=True,
            )
        except Sale.DoesNotExist:
            return Response(
                {"detail": "Sale not found."},
                status=404,
            )

        serializer = SaleSerializer(sale)

        return Response(serializer.data)


class SaleCreateView(APIView):
    permission_classes = [IsAuthenticated]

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

        serializer = SaleSerializer(
            data=request.data
        )

        if serializer.is_valid():
            sale = serializer.save(
                showroom=showroom
            )

            return Response(
                SaleSerializer(sale).data,
                status=201,
            )

        return Response(
            serializer.errors,
            status=400,
        )


class SaleConfirmView(APIView):
    permission_classes = [
        IsAuthenticated,
        CanManageSales,
    ]

    def post(self, request, sale_id):
        try:
            sale = Sale.objects.select_related(
                "showroom",
                "customer",
                "vehicle",
            ).get(
                id=sale_id,
                showroom__memberships__user=request.user,
                showroom__memberships__is_active=True,
            )
        except Sale.DoesNotExist:
            return Response(
                {"detail": "Sale not found."},
                status=404,
            )

        self.check_object_permissions(request, sale)

        if sale.status != Sale.Status.DRAFT:
            return Response(
                {
                    "detail": (
                        "Only draft sales can be confirmed."
                    )
                },
                status=400,
            )

        if not sale.customer.is_active:
            return Response(
                {"detail": "Customer is not active."},
                status=400,
            )

        if sale.vehicle.status != Vehicle.Status.AVAILABLE:
            return Response(
                {
                    "detail": (
                        "Vehicle is not available for sale."
                    )
                },
                status=400,
            )

        sale.status = Sale.Status.CONFIRMED

        sale.save(
            update_fields=[
                "status",
                "updated_at",
            ]
        )

        return Response(
            SaleSerializer(sale).data
        )


class SaleCompleteView(APIView):
    permission_classes = [
        IsAuthenticated,
        CanManageSales,
    ]

    def post(self, request, sale_id):
        with transaction.atomic():
            try:
                sale = Sale.objects.select_for_update().select_related(
                    "showroom",
                    "customer",
                    "vehicle",
                ).get(
                    id=sale_id,
                    showroom__memberships__user=request.user,
                    showroom__memberships__is_active=True,
                )
            except Sale.DoesNotExist:
                return Response(
                    {"detail": "Sale not found."},
                    status=404,
                )

            self.check_object_permissions(request, sale)

            if sale.status != Sale.Status.CONFIRMED:
                return Response(
                    {
                        "detail": (
                            "Only confirmed sales can be completed."
                        )
                    },
                    status=400,
                )

            if not sale.customer.is_active:
                return Response(
                    {"detail": "Customer is not active."},
                    status=400,
                )

            if sale.vehicle.status != Vehicle.Status.AVAILABLE:
                return Response(
                    {
                        "detail": (
                            "Vehicle is not available."
                        )
                    },
                    status=400,
                )

            sale.status = Sale.Status.COMPLETED
            sale.sale_date = timezone.now()

            sale.vehicle.status = Vehicle.Status.SOLD

            sale.vehicle.save(
                update_fields=[
                    "status",
                    "updated_at",
                ]
            )

            sale.save(
                update_fields=[
                    "status",
                    "sale_date",
                    "updated_at",
                ]
            )

        return Response(
            SaleSerializer(sale).data
        )


class SaleCancelView(APIView):
    permission_classes = [
        IsAuthenticated,
        CanManageSales,
    ]

    def post(self, request, sale_id):
        with transaction.atomic():
            try:
                sale = Sale.objects.select_for_update().select_related(
                    "showroom",
                    "customer",
                    "vehicle",
                ).get(
                    id=sale_id,
                    showroom__memberships__user=request.user,
                    showroom__memberships__is_active=True,
                )
            except Sale.DoesNotExist:
                return Response(
                    {"detail": "Sale not found."},
                    status=404,
                )

            self.check_object_permissions(request, sale)

            if sale.status not in [
                Sale.Status.DRAFT,
                Sale.Status.CONFIRMED,
            ]:
                return Response(
                    {
                        "detail": (
                            "Only draft or confirmed sales "
                            "can be cancelled."
                        )
                    },
                    status=400,
                )

            sale.status = Sale.Status.CANCELLED

            sale.save(
                update_fields=[
                    "status",
                    "updated_at",
                ]
            )

        return Response(
            SaleSerializer(sale).data
        )