from celery import shared_task
from .models import Bill

@shared_task
def check_pending_bills():
    pending_bills = Bill.objects.filter(status='PENDING')
    for bill in pending_bills:
        print(f"⚠️ Pending bill for Table {bill.table.table_number}")
