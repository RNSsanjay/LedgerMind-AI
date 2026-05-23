from decimal import Decimal

from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, render

from .forms import ProductForm, StockMovementForm
from .models import Product, StockMovement


@login_required
def home(request):
    products = Product.objects.all()
    low_stock = [p for p in products if p.needs_reorder]
    movements = StockMovement.objects.select_related("product")[:20]
    return render(
        request,
        "inventory/home.html",
        {"products": products, "low_stock": low_stock, "movements": movements},
    )


@login_required
def product_create(request):
    form = ProductForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect("inventory_home")
    return render(request, "inventory/product_form.html", {"form": form, "title": "New Product"})


@login_required
def movement_create(request):
    form = StockMovementForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        movement = form.save(commit=False)
        product = movement.product
        qty = movement.quantity
        if movement.movement_type == "in":
            product.quantity_on_hand += qty
        else:
            product.quantity_on_hand = max(Decimal("0"), product.quantity_on_hand - qty)
        product.save()
        movement.save()
        return redirect("inventory_home")
    return render(request, "inventory/movement_form.html", {"form": form, "title": "Stock Movement"})
