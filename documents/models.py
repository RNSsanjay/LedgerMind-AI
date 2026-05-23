from django.db import models


class BusinessDocument(models.Model):
    DOC_TYPES = [
        ("invoice", "Invoice"),
        ("purchase_order", "Purchase Order"),
        ("contract", "Contract"),
        ("receipt", "Receipt"),
        ("other", "Other"),
    ]

    title = models.CharField(max_length=200)
    doc_type = models.CharField(max_length=30, choices=DOC_TYPES, default="other")
    file = models.FileField(upload_to="documents/%Y/%m/")
    description = models.TextField(blank=True)
    ai_summary = models.TextField(blank=True)
    extracted_data = models.JSONField(default=dict, blank=True)
    uploaded_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-uploaded_at"]

    def __str__(self):
        return self.title
