from django import forms

from .models import ScrapDeal, ScrapGrade


class ScrapGradeForm(forms.ModelForm):
    class Meta:
        model = ScrapGrade
        fields = ["code", "material", "description", "buy_price_per_kg", "sell_price_per_kg"]
        widgets = {
            "code": forms.TextInput(attrs={"class": "form-input"}),
            "material": forms.TextInput(attrs={"class": "form-input"}),
            "description": forms.Textarea(attrs={"class": "form-textarea", "rows": 3}),
            "buy_price_per_kg": forms.NumberInput(attrs={"class": "form-input", "step": "0.01"}),
            "sell_price_per_kg": forms.NumberInput(attrs={"class": "form-input", "step": "0.01"}),
        }


class ScrapDealForm(forms.ModelForm):
    class Meta:
        model = ScrapDeal
        fields = [
            "deal_type",
            "grade",
            "party_name",
            "weight_kg",
            "rate_per_kg",
            "deal_date",
            "notes",
        ]
        widgets = {
            "deal_type": forms.Select(attrs={"class": "form-select"}),
            "grade": forms.Select(attrs={"class": "form-select"}),
            "party_name": forms.TextInput(attrs={"class": "form-input"}),
            "weight_kg": forms.NumberInput(attrs={"class": "form-input", "step": "0.01"}),
            "rate_per_kg": forms.NumberInput(attrs={"class": "form-input", "step": "0.01"}),
            "deal_date": forms.DateInput(attrs={"class": "form-input", "type": "date"}),
            "notes": forms.Textarea(attrs={"class": "form-textarea", "rows": 3}),
        }
