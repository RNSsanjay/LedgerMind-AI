from django.contrib import admin

from .models import GSTInvoice


@admin.register(GSTInvoice)
class GSTInvoiceAdmin(admin.ModelAdmin):
    list_display = (
        "invoice_number",
        "invoice_type",
        "party_name",
        "invoice_date",
        "total_amount",
        "filed_in_return",
    )
    list_filter = ("invoice_type", "filed_in_return")
