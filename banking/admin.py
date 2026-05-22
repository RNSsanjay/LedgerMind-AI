from django.contrib import admin

from .models import BankAccount, BankTransaction


class TransactionInline(admin.TabularInline):
    model = BankTransaction
    extra = 0


@admin.register(BankAccount)
class BankAccountAdmin(admin.ModelAdmin):
    list_display = ("bank_name", "account_number", "balance", "is_active")
    inlines = [TransactionInline]


@admin.register(BankTransaction)
class BankTransactionAdmin(admin.ModelAdmin):
    list_display = ("tx_date", "account", "tx_type", "amount", "reconciled")
    list_filter = ("reconciled", "tx_type")
