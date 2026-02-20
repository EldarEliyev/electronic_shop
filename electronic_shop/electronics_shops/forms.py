from django import forms
from .models import Device


class DeviceForm(forms.ModelForm):
    class Meta:
        model = Device
        fields = [
            "name",
            "description",
            "brand",
            "price",
            "discount_percent",
            "category",
            "stock_count",
            "power",
            "color",
            "image",
            "is_available",
        ]
        widgets = {
            "name": forms.TextInput(attrs={"class": "form-control", "placeholder": "Məhsulun adı"}),
            "description": forms.Textarea(attrs={"class": "form-control", "rows": 6, "placeholder": "Qısa təsvir"}),
            "brand": forms.TextInput(attrs={"class": "form-control", "placeholder": "Brend"}),
            "price": forms.NumberInput(attrs={"class": "form-control", "step": "0.01"}),
            "discount_percent": forms.NumberInput(attrs={"class": "form-control", "min": 0, "max": 100}),
            "category": forms.TextInput(attrs={"class": "form-control"}),
            "stock_count": forms.NumberInput(attrs={"class": "form-control"}),
            "power": forms.NumberInput(attrs={"class": "form-control"}),
            "color": forms.TextInput(attrs={"class": "form-control"}),
            "image": forms.ClearableFileInput(attrs={"class": "form-control-file", "accept": "image/*"}),
            "warranty_months": forms.DateInput(attrs={"class": "form-control", "type": "date"}),
            "is_available": forms.CheckboxInput(attrs={"class": "form-check-input"}),
        }

        