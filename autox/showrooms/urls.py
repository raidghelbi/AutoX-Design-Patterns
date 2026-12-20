from django.urls import path

from .views import MyShowroomsView, ShowroomDetailView


urlpatterns = [
    path("", MyShowroomsView.as_view(), name="my-showrooms"),
    path("<int:showroom_id>/", ShowroomDetailView.as_view(), name="showroom-detail"),
]