
from django.urls import path

from .views import (
    CarRequestListView,
    CarRequestCreateView,
    CarRequestDetailView,
    CarRequestUpdateView,
    CarRequestCancelView,
)

urlpatterns = [
    path("", CarRequestListView.as_view(), name="car-request-list"),
    path("create/", CarRequestCreateView.as_view(), name="car-request-create"),
    path("<int:request_id>/", CarRequestDetailView.as_view(), name="car-request-detail"),
    path("<int:request_id>/update/", CarRequestUpdateView.as_view(), name="car-request-update"),
    path("<int:request_id>/cancel/", CarRequestCancelView.as_view(), name="car-request-cancel"),
]
