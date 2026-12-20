from django.db import models


class CarRequest(models.Model):

    class Status(models.TextChoices):
        NEW = "NEW", "New"
        SEARCHING = "SEARCHING", "Searching"
        FOUND = "FOUND", "Found"
        QUOTED = "QUOTED", "Quoted"
        ACCEPTED = "ACCEPTED", "Accepted"
        COMPLETED = "COMPLETED", "Completed"
        CANCELLED = "CANCELLED", "Cancelled"

    customer = models.ForeignKey(
        "customers.Customer",
        on_delete=models.PROTECT,
        related_name="car_requests",
    )

    showroom = models.ForeignKey(
        "showrooms.Showroom",
        on_delete=models.PROTECT,
        related_name="car_requests",
    )

    brand = models.CharField(max_length=100)

    model = models.CharField(max_length=100)

    year = models.PositiveIntegerField(
        null=True,
        blank=True,
    )

    fuel_type = models.CharField(
        max_length=20,
        blank=True,
    )

    transmission = models.CharField(
        max_length=20,
        blank=True,
    )

    color = models.CharField(
        max_length=50,
        blank=True,
    )

    budget = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        null=True,
        blank=True,
    )

    notes = models.TextField(
        blank=True,
    )

    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.NEW,
    )

    created_at = models.DateTimeField(
        auto_now_add=True,
    )

    updated_at = models.DateTimeField(
        auto_now=True,
    )

    def __str__(self):
        return f"{self.brand} {self.model} - {self.customer}"