from rest_framework import serializers

from .models import Customer


class CustomerSerializer(serializers.ModelSerializer):

    class Meta:
        model = Customer
        fields = [
            "id",
            "first_name",
            "last_name",
            "customer_type",
            "email",
            "phone",
            "company_name",
            "address",
            "city",
            "country",
            "notes",
            "is_active",
            "created_at",
            "updated_at",
        ]

        read_only_fields = [
            "id",
            "created_at",
            "updated_at",
        ]

    def validate(self, attrs):
        customer_type = attrs.get(
            "customer_type",
            getattr(
                self.instance,
                "customer_type",
                Customer.CustomerType.INDIVIDUAL,
            ),
        )

        company_name = attrs.get(
            "company_name",
            getattr(self.instance, "company_name", ""),
        )

        if (
            customer_type == Customer.CustomerType.COMPANY
            and not company_name
        ):
            raise serializers.ValidationError({
                "company_name": "Company name is required for company customers."
            })

        return attrs