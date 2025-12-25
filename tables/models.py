from django.db import models

class TableStatus(models.TextChoices):
    AVAILABLE = "AVAILABLE", "Available"
    OCCUPIED = "OCCUPIED", "Occupied"
    BILL_REQUESTED = "BILL_REQUESTED", "Bill Requested"
    CLOSED = "CLOSED", "Closed"


class Table(models.Model):
    table_number = models.PositiveIntegerField(unique=True)
    seating_capacity = models.PositiveIntegerField()
    status = models.CharField(
        max_length=20,
        choices=TableStatus.choices,
        default=TableStatus.AVAILABLE
    )

    def __str__(self):
        return f"Table {self.table_number}"
