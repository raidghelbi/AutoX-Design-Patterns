from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import Lead
from .serializers import LeadSerializer
from showrooms.models import Showroom


class LeadListView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        leads = Lead.objects.filter(
            showroom__memberships__user=request.user,
            showroom__memberships__is_active=True,
        ).select_related(
            "customer",
            "showroom",
            "interested_vehicle",
        )

        serializer = LeadSerializer(leads, many=True)

        return Response(serializer.data)


class LeadDetailView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, lead_id):
        try:
            lead = Lead.objects.select_related(
                "customer",
                "showroom",
                "interested_vehicle",
            ).get(
                id=lead_id,
                showroom__memberships__user=request.user,
                showroom__memberships__is_active=True,
            )
        except Lead.DoesNotExist:
            return Response(
                {"detail": "Lead not found."},
                status=404,
            )

        serializer = LeadSerializer(lead)

        return Response(serializer.data)


class LeadCreateView(APIView):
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
                {"detail": "You do not have permission to create leads."},
                status=403,
            )

        serializer = LeadSerializer(data=request.data)

        if serializer.is_valid():
            lead = serializer.save(
                showroom=showroom
            )

            return Response(
                LeadSerializer(lead).data,
                status=201,
            )

        return Response(
            serializer.errors,
            status=400,
        )


class LeadUpdateView(APIView):
    permission_classes = [IsAuthenticated]

    def patch(self, request, lead_id):
        try:
            lead = Lead.objects.select_related(
                "showroom",
                "interested_vehicle",
                "customer",
            ).get(
                id=lead_id,
                showroom__memberships__user=request.user,
                showroom__memberships__is_active=True,
            )
        except Lead.DoesNotExist:
            return Response(
                {"detail": "Lead not found."},
                status=404,
            )

        has_permission = request.user.memberships.filter(
            showroom=lead.showroom,
            is_active=True,
            role__in=["OWNER", "MANAGER"],
        ).exists()

        if not has_permission:
            return Response(
                {"detail": "You do not have permission to update leads."},
                status=403,
            )

        if "showroom_id" in request.data:
            return Response(
                {"showroom_id": "Lead showroom cannot be changed."},
                status=400,
            )

        serializer = LeadSerializer(
            lead,
            data=request.data,
            partial=True,
        )

        if serializer.is_valid():
            lead = serializer.save()

            return Response(
                LeadSerializer(lead).data
            )

        return Response(
            serializer.errors,
            status=400,
        )