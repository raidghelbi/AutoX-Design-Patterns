from rest_framework import serializers

from .models import Vehicle


class VehicleSerializer(serializers.ModelSerializer):
    showroom_id = serializers.IntegerField(
        write_only=True,
        required=False
    )

    class Meta:
        model = Vehicle
        fields = [
            "id",
            "showroom_id",
            "brand",
            "model",
            "year",
            "price",
            "mileage",
            "fuel_type",
            "transmission",
            "color",
            "description",
            "image",
            "status",
            "created_at",
            "updated_at",
        ]

        read_only_fields = [
            "id",
            "status",
            "created_at",
            "updated_at",
        ]

    def validate_year(self, value):
        if value < 1900:
            raise serializers.ValidationError(
                "Vehicle year must be 1900 or later."
            )

        return value

    def validate_price(self, value):
        if value <= 0:
            raise serializers.ValidationError(
                "Price must be greater than zero."
            )

        return value

    def validate_mileage(self, value):
        if value < 0:
            raise serializers.ValidationError(
                "Mileage cannot be negative."
            )

        return value

    def validate(self, attrs):
        if self.instance is not None and "showroom_id" in attrs:
            raise serializers.ValidationError({
                "showroom_id": "Vehicle showroom cannot be changed."
            })

        return attrs