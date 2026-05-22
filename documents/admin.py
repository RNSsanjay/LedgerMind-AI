from django.contrib import admin

from .models import BusinessDocument


@admin.register(BusinessDocument)
class BusinessDocumentAdmin(admin.ModelAdmin):
    list_display = ("title", "doc_type", "uploaded_at")
    list_filter = ("doc_type",)
