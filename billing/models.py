from django.db import models
from tables.models import Table
from orders.models import OrderItem
from decimal import Decimal
from billing.services import calculate_bill_for_table
from django.db.models.signals import post_save
from django.dispatch import receiver
from tables.models import TableStatus

class Bill(models.Model):
    BILL_STATUS_CHOICES = [
        ('NOT_GENERATED', 'Not Generated'),
        ('PENDING', 'Pending Payment'),
        ('PAID', 'Paid'),
    ]

    table = models.OneToOneField(Table, on_delete=models.CASCADE)
    total_amount = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    tax_amount = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    status = models.CharField(
        max_length=20,
        choices=BILL_STATUS_CHOICES,
        default='NOT_GENERATED'
    )
    created_at = models.DateTimeField(auto_now_add=True)
    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["table"],
                name="unique_bill_per_table"
            )
        ]

    def __str__(self):
        return f"Bill - Table {self.table.table_number}"


    def calculate_bill(self):
        subtotal, tax, total = calculate_bill_for_table(self.table)
        self.tax_amount = tax
        self.total_amount = total
        self.status = 'PENDING'
        self.save()


