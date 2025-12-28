from django.db import models
from tables.models import Table
from billing.services import calculate_bill_for_table

class Bill(models.Model):
    table = models.OneToOneField(Table, on_delete=models.CASCADE)
    total_amount = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    tax_amount = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    status = models.CharField(max_length=20)
    created_at = models.DateTimeField(auto_now_add=True)

    def calculate_bill(self):
        subtotal, tax, total = calculate_bill_for_table(self.table)
        self.tax_amount = tax
        self.total_amount = total
        self.status = 'PENDING'
        self.save()

    def get_bill_items(self):
        """
        Returns all order items (menu items + quantities)
        associated with this bill's table.
        """
        from orders.models import OrderItem
        return OrderItem.objects.filter(order__table=self.table)

    def __str__(self):
        return f"Bill - Table {self.table.table_number}"
