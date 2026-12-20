from django.urls import path

from .views import (
    LeadListView,
    LeadDetailView,
    LeadCreateView,
    LeadUpdateView,
)

urlpatterns = [
    path("", LeadListView.as_view(), name="lead-list"),
    path("create/", LeadCreateView.as_view(), name="lead-create"),
    path("<int:lead_id>/", LeadDetailView.as_view(), name="lead-detail"),
    path(
        "<int:lead_id>/update/",
        LeadUpdateView.as_view(),
        name="lead-update",
    ),
]