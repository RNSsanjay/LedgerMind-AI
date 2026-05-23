from django.contrib import admin

from .models import Account, JournalEntry


@admin.register(Account)
class AccountAdmin(admin.ModelAdmin):
    list_display = ("code", "name", "account_type", "balance")
    list_filter = ("account_type",)


@admin.register(JournalEntry)
class JournalEntryAdmin(admin.ModelAdmin):
    list_display = ("entry_date", "account", "entry_type", "amount", "description")
    list_filter = ("entry_type", "entry_date")
