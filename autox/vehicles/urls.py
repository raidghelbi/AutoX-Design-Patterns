from django.urls import path

from .views import (
    VehicleListView,
    VehicleDetailView,
    VehicleCreateView,
    VehicleUpdateView,
    VehicleDeleteView,
)

urlpatterns = [
    path("", VehicleListView.as_view(), name="vehicle-list"),
    path("create/", VehicleCreateView.as_view(), name="vehicle-create"),
    path(
        "<int:vehicle_id>/",
        VehicleDetailView.as_view(),
        name="vehicle-detail",
    ),
    path(
        "<int:vehicle_id>/update/",
        VehicleUpdateView.as_view(),
        name="vehicle-update",
    ),

    path(
       "<int:vehicle_id>/delete/",
       VehicleDeleteView.as_view(),
       name="vehicle-delete",
    ),
]