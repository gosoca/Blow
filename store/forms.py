from django import forms
from .models import CellPhone, Accessory, Case


class CellPhoneForm(forms.ModelForm):
    class Meta:
        model = CellPhone
        fields = ["name", "description", "price", "stock", "image"]


class AccessoryForm(forms.ModelForm):
    class Meta:
        model = Accessory
        fields = ["name", "category", "description", "price", "stock", "image"]


class CaseForm(forms.ModelForm):
    class Meta:
        model = Case
        fields = ["name", "phone_model", "category", "description", "price", "stock", "image"]
