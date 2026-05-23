from django import forms

from .models import BankAccount, BankTransaction


class BankAccountForm(forms.ModelForm):
    class Meta:
        model = BankAccount
        fields = ["bank_name", "account_number", "ifsc", "balance"]
        widgets = {
            "bank_name": forms.TextInput(attrs={"class": "form-input"}),
            "account_number": forms.TextInput(attrs={"class": "form-input"}),
            "ifsc": forms.TextInput(attrs={"class": "form-input"}),
            "balance": forms.NumberInput(attrs={"class": "form-input", "step": "0.01"}),
        }


class BankTransactionForm(forms.ModelForm):
    class Meta:
        model = BankTransaction
        fields = ["account", "tx_type", "amount", "description", "reference", "tx_date", "reconciled"]
        widgets = {
            "account": forms.Select(attrs={"class": "form-select"}),
            "tx_type": forms.Select(attrs={"class": "form-select"}),
            "amount": forms.NumberInput(attrs={"class": "form-input", "step": "0.01"}),
            "description": forms.TextInput(attrs={"class": "form-input"}),
            "reference": forms.TextInput(attrs={"class": "form-input"}),
            "tx_date": forms.DateInput(attrs={"class": "form-input", "type": "date"}),
            "reconciled": forms.CheckboxInput(attrs={"class": "form-checkbox"}),
        }
