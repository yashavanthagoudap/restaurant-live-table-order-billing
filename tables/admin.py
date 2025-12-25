from django.contrib import admin
from .models import Table

@admin.register(Table)
class TableAdmin(admin.ModelAdmin):
    list_display = ('table_number', 'seating_capacity', 'status')
    list_filter = ('status',)
