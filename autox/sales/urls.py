from django.urls import path

from .views import (
    SaleListView,
    SaleDetailView,
    SaleCreateView,
    SaleConfirmView,
    SaleCompleteView,
    SaleCancelView,
)


urlpatterns = [
    path(
        "",
        SaleListView.as_view(),
        name="sale-list",
    ),

    path(
        "create/",
        SaleCreateView.as_view(),
        name="sale-create",
    ),

    path(
        "<int:sale_id>/",
        SaleDetailView.as_view(),
        name="sale-detail",
    ),

    path(
        "<int:sale_id>/confirm/",
        SaleConfirmView.as_view(),
        name="sale-confirm",
    ),

    path(
        "<int:sale_id>/complete/",
        SaleCompleteView.as_view(),
        name="sale-complete",
    ),
    path(
        "<int:sale_id>/cancel/",
        SaleCancelView.as_view(),
        name="sale-cancel",
    ),
]