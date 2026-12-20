
from rest_framework import serializers

from .models import CarRequest
from showrooms.models import Showroom


class CarRequestSerializer(serializers.ModelSerializer):
    showroom_id = serializers.PrimaryKeyRelatedField(
        source="showroom",
        queryset=Showroom.objects.filter(is_active=True),
        write_only=True,
        required=False,
    )

    class Meta:
        model = CarRequest
        fields = [
            "id",
            "showroom_id",
            "customer",
            "brand",
            "model",
            "year",
            "fuel_type",
            "transmission",
            "color",
            "budget",
            "notes",
            "status",
            "created_at",
            "updated_at",
        ]
        read_only_fields = [
            "id",
            "created_at",
            "updated_at",
        ]

    def validate(self, attrs):
        showroom = attrs.get("showroom")

        if showroom is None and self.instance is not None:
            showroom = self.instance.showroom

        if showroom is None:
            raise serializers.ValidationError({
                "showroom_id": "Showroom is required."
            })

        customer = attrs.get("customer")
        if customer is None and self.instance is not None:
            customer = self.instance.customer

        if customer is not None:
            belongs_to_showroom = customer.showroom_links.filter(
                showroom_id=showroom.pk,
                is_active=True,
            ).exists()

            if not belongs_to_showroom:
                raise serializers.ValidationError({
                    "customer": (
                        "Customer must belong to "
                        "the selected showroom."
                    )
                })

        year = attrs.get("year")
        if year is not None and not 1900 <= year <= 2100:
            raise serializers.ValidationError({
                "year": "Year must be between 1900 and 2100."
            })

        budget = attrs.get("budget")
        if budget is not None and budget <= 0:
            raise serializers.ValidationError({
                "budget": "Budget must be greater than zero."
            })

        return attrs
