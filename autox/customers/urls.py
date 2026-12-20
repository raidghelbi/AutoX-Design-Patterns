from django.urls import path

from .views import (
    CustomerListView,
    CustomerDetailView,
    CustomerCreateView,
    CustomerUpdateView,
    CustomerDeactivateView,
)

urlpatterns = [
    path(
        "",
        CustomerListView.as_view(),
        name="customer-list",
    ),
    path(
        "create/",
        CustomerCreateView.as_view(),
        name="customer-create",
    ),
    path(
        "<int:customer_id>/",
        CustomerDetailView.as_view(),
        name="customer-detail",
    ),
    path(
        "<int:customer_id>/update/",
        CustomerUpdateView.as_view(),
        name="customer-update",
    ),
    path(
        "<int:customer_id>/deactivate/",
        CustomerDeactivateView.as_view(),
        name="customer-deactivate",
    ),
]