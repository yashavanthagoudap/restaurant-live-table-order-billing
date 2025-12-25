from decimal import Decimal
from orders.models import OrderItem
from django.db import transaction
from tables.models import TableStatus

def calculate_bill_for_table(table):
    items = OrderItem.objects.filter(order__table=table)

    subtotal = sum(
        item.menu_item.price * item.quantity
        for item in items
    )

    tax = subtotal * Decimal("0.05")
    return subtotal, tax, subtotal + tax


@transaction.atomic
def mark_bill_as_paid(bill):
    """
    Marks bill as PAID and resets table status atomically.
    """
    bill.status = 'PAID'
    bill.save()

    table = bill.table
    table.status = TableStatus.AVAILABLE
    table.save()
