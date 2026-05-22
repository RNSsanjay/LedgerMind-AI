from django import forms

from .models import BusinessDocument


class BusinessDocumentForm(forms.ModelForm):
    class Meta:
        model = BusinessDocument
        fields = ["title", "doc_type", "file", "description"]
        widgets = {
            "title": forms.TextInput(attrs={"class": "form-input"}),
            "doc_type": forms.Select(attrs={"class": "form-select"}),
            "file": forms.FileInput(attrs={"class": "form-file"}),
            "description": forms.Textarea(attrs={"class": "form-textarea", "rows": 3}),
        }
