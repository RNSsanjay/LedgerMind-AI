from django.db import models


class ScrapGrade(models.Model):
    code = models.CharField(max_length=20, unique=True)
    material = models.CharField(max_length=80)
    description = models.TextField(blank=True)
    buy_price_per_kg = models.DecimalField(max_digits=10, decimal_places=2)
    sell_price_per_kg = models.DecimalField(max_digits=10, decimal_places=2)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["material"]

    def __str__(self):
        return f"{self.code} — {self.material}"


class ScrapDeal(models.Model):
    DEAL_TYPES = [
        ("buy", "Purchase"),
        ("sell", "Sale"),
    ]

    deal_type = models.CharField(max_length=10, choices=DEAL_TYPES)
    grade = models.ForeignKey(ScrapGrade, on_delete=models.PROTECT, related_name="deals")
    party_name = models.CharField(max_length=120)
    weight_kg = models.DecimalField(max_digits=12, decimal_places=2)
    rate_per_kg = models.DecimalField(max_digits=10, decimal_places=2)
    total_amount = models.DecimalField(max_digits=14, decimal_places=2)
    deal_date = models.DateField()
    notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-deal_date"]

    def __str__(self):
        return f"{self.deal_date} {self.deal_type} {self.grade.code}"

    def save(self, *args, **kwargs):
        self.total_amount = self.weight_kg * self.rate_per_kg
        super().save(*args, **kwargs)
