from django.db import models


class GSTInvoice(models.Model):
    INVOICE_TYPES = [
        ("sales", "Sales"),
        ("purchase", "Purchase"),
    ]

    invoice_number = models.CharField(max_length=50)
    invoice_type = models.CharField(max_length=20, choices=INVOICE_TYPES)
    party_name = models.CharField(max_length=120)
    party_gstin = models.CharField(max_length=15, blank=True)
    invoice_date = models.DateField()
    taxable_value = models.DecimalField(max_digits=14, decimal_places=2)
    cgst = models.DecimalField(max_digits=14, decimal_places=2, default=0)
    sgst = models.DecimalField(max_digits=14, decimal_places=2, default=0)
    igst = models.DecimalField(max_digits=14, decimal_places=2, default=0)
    total_amount = models.DecimalField(max_digits=14, decimal_places=2)
    hsn_sac = models.CharField(max_length=20, blank=True)
    filed_in_return = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-invoice_date"]

    def __str__(self):
        return f"{self.invoice_number} — {self.party_name}"
