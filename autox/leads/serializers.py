from rest_framework import serializers

from .models import Lead


class LeadSerializer(serializers.ModelSerializer):
    showroom_id = serializers.IntegerField(
        write_only=True,
        required=False,
    )

    class Meta:
        model = Lead
        fields = [
            "id",
            "showroom_id",
            "customer",
            "status",
            "source",
            "interested_vehicle",
            "notes",
            "created_at",
            "updated_at",
        ]

        read_only_fields = [
            "id",
            "created_at",
            "updated_at",
        ]

    def validate(self, attrs):
        # Determine the showroom
        showroom_id = attrs.get("showroom_id")

        if showroom_id is None and self.instance is not None:
            showroom_id = self.instance.showroom_id

        if showroom_id is None:
            raise serializers.ValidationError({
                "showroom_id": "Showroom is required."
            })

        # Validate customer belongs to this showroom
        customer = attrs.get("customer")

        if customer is not None:
            if not customer.showroom_links.filter(
                showroom_id=showroom_id,
                is_active=True,
            ).exists():
                raise serializers.ValidationError({
                    "customer": (
                        "Customer must belong to the selected showroom."
                    )
                })

        # Validate interested vehicle belongs to this showroom
        vehicle = attrs.get("interested_vehicle")

        if vehicle is not None:
            if vehicle.showroom_id != showroom_id:
                raise serializers.ValidationError({
                    "interested_vehicle": (
                        "Vehicle must belong to the selected showroom."
                    )
                })

        return attrs