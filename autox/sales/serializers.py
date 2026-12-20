from rest_framework import serializers

from .models import Sale
from vehicles.models import Vehicle


class SaleSerializer(serializers.ModelSerializer):

    showroom_id = serializers.IntegerField(
        write_only=True,
        required=True,
    )

    class Meta:
        model = Sale
        fields = [
            "id",
            "showroom_id",
            "customer",
            "vehicle",
            "sale_price",
            "status",
            "sale_date",
            "notes",
            "created_at",
            "updated_at",
        ]

        read_only_fields = [
            "id",
            "status",
            "sale_date",
            "created_at",
            "updated_at",
        ]

    def validate_sale_price(self, value):
        if value <= 0:
            raise serializers.ValidationError(
                "Sale price must be greater than zero."
            )

        return value

    def validate(self, attrs):
        showroom_id = attrs.get(
            "showroom_id",
            getattr(self.instance, "showroom_id", None),
        )

        customer = attrs.get("customer")

        if customer is not None:
            if not customer.is_active:
                raise serializers.ValidationError({
                    "customer": "Customer is not active."
                })

        vehicle = attrs.get("vehicle")

        if vehicle is not None:

            if vehicle.showroom_id != showroom_id:
                raise serializers.ValidationError({
                    "vehicle": (
                        "Vehicle must belong to the selected showroom."
                    )
                })

            if vehicle.status != Vehicle.Status.AVAILABLE:
                raise serializers.ValidationError({
                    "vehicle": (
                        "Vehicle is not available for sale."
                    )
                })

            existing_sale = Sale.objects.filter(
                vehicle=vehicle,
            ).exclude(
                status=Sale.Status.CANCELLED,
            )

            if self.instance is not None:
                existing_sale = existing_sale.exclude(
                    id=self.instance.id
                )

            if existing_sale.exists():
                raise serializers.ValidationError({
                    "vehicle": (
                        "This vehicle already has a sale."
                    )
                })

        return attrs