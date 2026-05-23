from django import forms

from .models import Product, StockMovement


class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = ["sku", "name", "unit", "quantity_on_hand", "reorder_level", "unit_cost"]
        widgets = {
            "sku": forms.TextInput(attrs={"class": "form-input"}),
            "name": forms.TextInput(attrs={"class": "form-input"}),
            "unit": forms.TextInput(attrs={"class": "form-input"}),
            "quantity_on_hand": forms.NumberInput(attrs={"class": "form-input", "step": "0.01"}),
            "reorder_level": forms.NumberInput(attrs={"class": "form-input", "step": "0.01"}),
            "unit_cost": forms.NumberInput(attrs={"class": "form-input", "step": "0.01"}),
        }


class StockMovementForm(forms.ModelForm):
    class Meta:
        model = StockMovement
        fields = ["product", "movement_type", "quantity", "reference", "notes", "movement_date"]
        widgets = {
            "product": forms.Select(attrs={"class": "form-select"}),
            "movement_type": forms.Select(attrs={"class": "form-select"}),
            "quantity": forms.NumberInput(attrs={"class": "form-input", "step": "0.01"}),
            "reference": forms.TextInput(attrs={"class": "form-input"}),
            "notes": forms.TextInput(attrs={"class": "form-input"}),
            "movement_date": forms.DateInput(attrs={"class": "form-input", "type": "date"}),
        }
