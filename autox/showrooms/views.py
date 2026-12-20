from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import Showroom


class MyShowroomsView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        showrooms = Showroom.objects.filter(
            memberships__user=request.user,
            memberships__is_active=True,
        ).distinct()

        data = []

        for showroom in showrooms:
            data.append({
                "id": showroom.id,
                "name": showroom.name,
                "slug": showroom.slug,
                "city": showroom.city,
                "country": showroom.country,
            })

        return Response(data)


class ShowroomDetailView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, showroom_id):
        try:
            showroom = Showroom.objects.get(
                id=showroom_id,
                memberships__user=request.user,
                memberships__is_active=True,
            )
        except Showroom.DoesNotExist:
            return Response(
                {"detail": "Showroom not found."},
                status=404,
            )

        return Response({
            "id": showroom.id,
            "name": showroom.name,
            "slug": showroom.slug,
            "city": showroom.city,
            "country": showroom.country,
            "phone": showroom.phone,
            "email": showroom.email,
            "address": showroom.address,
            "description": showroom.description,
        })