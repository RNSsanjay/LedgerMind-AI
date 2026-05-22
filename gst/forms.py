from django import forms

from .models import GSTInvoice


class GSTInvoiceForm(forms.ModelForm):
    class Meta:
        model = GSTInvoice
        fields = [
            "invoice_number",
            "invoice_type",
            "party_name",
            "party_gstin",
            "invoice_date",
            "taxable_value",
            "cgst",
            "sgst",
            "igst",
            "total_amount",
            "hsn_sac",
            "filed_in_return",
        ]
        widgets = {
            "invoice_number": forms.TextInput(attrs={"class": "form-input"}),
            "invoice_type": forms.Select(attrs={"class": "form-select"}),
            "party_name": forms.TextInput(attrs={"class": "form-input"}),
            "party_gstin": forms.TextInput(attrs={"class": "form-input"}),
            "invoice_date": forms.DateInput(attrs={"class": "form-input", "type": "date"}),
            "taxable_value": forms.NumberInput(attrs={"class": "form-input", "step": "0.01"}),
            "cgst": forms.NumberInput(attrs={"class": "form-input", "step": "0.01"}),
            "sgst": forms.NumberInput(attrs={"class": "form-input", "step": "0.01"}),
            "igst": forms.NumberInput(attrs={"class": "form-input", "step": "0.01"}),
            "total_amount": forms.NumberInput(attrs={"class": "form-input", "step": "0.01"}),
            "hsn_sac": forms.TextInput(attrs={"class": "form-input"}),
            "filed_in_return": forms.CheckboxInput(attrs={"class": "form-checkbox"}),
        }
