from django.db import models
from tables.models import Table
from menu.models import MenuItem
from tables.models import TableStatus
from django.db.models.signals import post_save
from django.dispatch import receiver


class Order(models.Model):
    STATUS_CHOICES = [
        ('PLACED', 'Placed'),
        ('IN_KITCHEN', 'In Kitchen'),
        ('SERVED', 'Served'),
    ]

    table = models.ForeignKey(
        Table,
        on_delete=models.CASCADE,
        db_index=True
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='PLACED',
        db_index=True
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Order {self.id} - Table {self.table.table_number}"


class OrderItem(models.Model):
    order = models.ForeignKey(
        Order,
        related_name='items',
        on_delete=models.CASCADE
    )
    menu_item = models.ForeignKey(MenuItem, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)

    class Meta:
        constraints = [
            models.CheckConstraint(
                check=models.Q(quantity__gt=0),
                name="quantity_gt_0"
            )
        ]



@receiver(post_save, sender=Order)
def set_table_occupied(sender, instance, created, **kwargs):
    if created and instance.table.status == TableStatus.AVAILABLE:
        instance.table.status = 'OCCUPIED'
        instance.table.save()
