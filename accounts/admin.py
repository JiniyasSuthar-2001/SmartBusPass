from django.contrib import admin
from .models import BusPass, Transaction
from django.utils.html import format_html
from django.utils import timezone

# ------------------------------
# BusPass Admin
# ------------------------------
@admin.register(BusPass)
class BusPassAdmin(admin.ModelAdmin):
    list_display = ('user', 'balance', 'valid_until', 'status_display')
    search_fields = ('user__username',)
    list_filter = ('valid_until',)

    def status_display(self, obj):
        if obj.valid_until >= timezone.now().date():
            return format_html('<span style="color: green;">Valid</span>')
        else:
            return format_html('<span style="color: red;">Expired</span>')
    status_display.short_description = 'Status'

# ------------------------------
# Transaction Admin
# ------------------------------
@admin.register(Transaction)
class TransactionAdmin(admin.ModelAdmin):
    list_display = ('bus_pass', 'amount', 'description', 'timestamp')
    list_filter = ('timestamp',)
    search_fields = ('bus_pass__user__username', 'description')
    ordering = ('-timestamp',)
