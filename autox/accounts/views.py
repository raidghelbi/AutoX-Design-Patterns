from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView


class MeView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        return Response({
            "id": request.user.id,
            "email": request.user.email,
        })


class MyShowroomsView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        memberships = request.user.memberships.filter(
            is_active=True
        ).select_related("showroom")

        data = []

        for membership in memberships:
            data.append({
                "id": membership.showroom.id,
                "name": membership.showroom.name,
                "slug": membership.showroom.slug,
                "role": membership.role,
            })

        return Response(data)