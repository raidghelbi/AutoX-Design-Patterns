from django.db import models


class Vehicle(models.Model):

    class FuelType(models.TextChoices):
        PETROL = "PETROL", "Petrol"
        DIESEL = "DIESEL", "Diesel"
        HYBRID = "HYBRID", "Hybrid"
        ELECTRIC = "ELECTRIC", "Electric"

    class TransmissionType(models.TextChoices):
        MANUAL = "MANUAL", "Manual"
        AUTOMATIC = "AUTOMATIC", "Automatic"

    class Status(models.TextChoices):
        AVAILABLE = "AVAILABLE", "Available"
        RESERVED = "RESERVED", "Reserved"
        SOLD = "SOLD", "Sold"

    showroom = models.ForeignKey(
        "showrooms.Showroom",
        on_delete=models.CASCADE,
        related_name="vehicles",
    )

    brand = models.CharField(max_length=100)
    model = models.CharField(max_length=100)

    year = models.PositiveIntegerField()

    price = models.DecimalField(
        max_digits=12,
        decimal_places=2,
    )

    mileage = models.PositiveIntegerField(default=0)

    fuel_type = models.CharField(
        max_length=20,
        choices=FuelType.choices,
    )

    transmission = models.CharField(
        max_length=20,
        choices=TransmissionType.choices,
    )

    color = models.CharField(max_length=50, blank=True)

    description = models.TextField(blank=True)

    image = models.ImageField(
        upload_to="vehicles/",
        blank=True,
        null=True,
    )

    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.AVAILABLE,
    )

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.brand} {self.model} ({self.year})"