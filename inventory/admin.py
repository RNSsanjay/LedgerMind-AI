from django.contrib import admin

from .models import Product, StockMovement


class MovementInline(admin.TabularInline):
    model = StockMovement
    extra = 0


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ("sku", "name", "quantity_on_hand", "reorder_level", "unit_cost")
    inlines = [MovementInline]


@admin.register(StockMovement)
class StockMovementAdmin(admin.ModelAdmin):
    list_display = ("movement_date", "product", "movement_type", "quantity")
