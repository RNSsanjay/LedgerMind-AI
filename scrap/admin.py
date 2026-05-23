from django.contrib import admin

from .models import ScrapDeal, ScrapGrade


@admin.register(ScrapGrade)
class ScrapGradeAdmin(admin.ModelAdmin):
    list_display = ("code", "material", "buy_price_per_kg", "sell_price_per_kg")


@admin.register(ScrapDeal)
class ScrapDealAdmin(admin.ModelAdmin):
    list_display = ("deal_date", "deal_type", "grade", "party_name", "weight_kg", "total_amount")
    list_filter = ("deal_type",)
