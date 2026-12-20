from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import Customer, CustomerShowroom
from .serializers import CustomerSerializer
from showrooms.models import Showroom


class CustomerListView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        customers = Customer.objects.filter(
            showroom_links__showroom__memberships__user=request.user,
            showroom_links__showroom__memberships__is_active=True,
            showroom_links__is_active=True,
            is_active=True,
        ).distinct()

        serializer = CustomerSerializer(customers, many=True)
        return Response(serializer.data)


class CustomerDetailView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, customer_id):
        try:
            customer = Customer.objects.get(
                id=customer_id,
                showroom_links__showroom__memberships__user=request.user,
                showroom_links__showroom__memberships__is_active=True,
                showroom_links__is_active=True,
                is_active=True,
            )
        except Customer.DoesNotExist:
            return Response(
                {"detail": "Customer not found."},
                status=404,
            )

        serializer = CustomerSerializer(customer)
        return Response(serializer.data)


class CustomerCreateView(APIView):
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

        has_permission = request.user.memberships.filter(
            showroom=showroom,
            is_active=True,
            role__in=["OWNER", "MANAGER"],
        ).exists()

        if not has_permission:
            return Response(
                {"detail": "You do not have permission to create customers."},
                status=403,
            )

        serializer = CustomerSerializer(data=request.data)

        if serializer.is_valid():
            customer = serializer.save()

            CustomerShowroom.objects.create(
                customer=customer,
                showroom=showroom,
            )

            return Response(
                CustomerSerializer(customer).data,
                status=201,
            )

        return Response(serializer.errors, status=400)


class CustomerUpdateView(APIView):
    permission_classes = [IsAuthenticated]

    def patch(self, request, customer_id):
        try:
            customer = Customer.objects.get(
                id=customer_id,
                showroom_links__showroom__memberships__user=request.user,
                showroom_links__showroom__memberships__is_active=True,
                showroom_links__is_active=True,
                is_active=True,
            )
        except Customer.DoesNotExist:
            return Response(
                {"detail": "Customer not found."},
                status=404,
            )

        has_permission = request.user.memberships.filter(
            showroom__customer_links__customer=customer,
            showroom__customer_links__is_active=True,
            showroom__memberships__is_active=True,
            role__in=["OWNER", "MANAGER"],
        ).exists()

        if not has_permission:
            return Response(
                {"detail": "You do not have permission to update customers."},
                status=403,
            )

        serializer = CustomerSerializer(
            customer,
            data=request.data,
            partial=True,
        )

        if serializer.is_valid():
            customer = serializer.save()
            return Response(CustomerSerializer(customer).data)

        return Response(serializer.errors, status=400)


class CustomerDeactivateView(APIView):
    permission_classes = [IsAuthenticated]

    def patch(self, request, customer_id):
        try:
            customer = Customer.objects.get(
                id=customer_id,
                showroom_links__showroom__memberships__user=request.user,
                showroom_links__showroom__memberships__is_active=True,
                showroom_links__is_active=True,
                is_active=True,
            )
        except Customer.DoesNotExist:
            return Response(
                {"detail": "Customer not found."},
                status=404,
            )

        has_permission = request.user.memberships.filter(
            showroom__customer_links__customer=customer,
            showroom__customer_links__is_active=True,
            showroom__memberships__is_active=True,
            role__in=["OWNER", "MANAGER"],
        ).exists()

        if not has_permission:
            return Response(
                {"detail": "You do not have permission to deactivate customers."},
                status=403,
            )

        customer.is_active = False
        customer.save(update_fields=["is_active", "updated_at"])

        return Response(
            {"detail": "Customer deactivated successfully."}
        )