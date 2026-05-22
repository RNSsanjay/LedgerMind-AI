from django import forms

from .models import Account, JournalEntry


class AccountForm(forms.ModelForm):
    class Meta:
        model = Account
        fields = ["code", "name", "account_type", "balance"]
        widgets = {
            "code": forms.TextInput(attrs={"class": "form-input"}),
            "name": forms.TextInput(attrs={"class": "form-input"}),
            "account_type": forms.Select(attrs={"class": "form-select"}),
            "balance": forms.NumberInput(attrs={"class": "form-input", "step": "0.01"}),
        }


class JournalEntryForm(forms.ModelForm):
    class Meta:
        model = JournalEntry
        fields = ["account", "entry_type", "amount", "description", "reference", "entry_date"]
        widgets = {
            "account": forms.Select(attrs={"class": "form-select"}),
            "entry_type": forms.Select(attrs={"class": "form-select"}),
            "amount": forms.NumberInput(attrs={"class": "form-input", "step": "0.01"}),
            "description": forms.TextInput(attrs={"class": "form-input"}),
            "reference": forms.TextInput(attrs={"class": "form-input"}),
            "entry_date": forms.DateInput(attrs={"class": "form-input", "type": "date"}),
        }
