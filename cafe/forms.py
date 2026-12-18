from django import forms
from .models import CafeOrder, MenuItem


class MenuItemForm(forms.ModelForm):
    class Meta:
        model = MenuItem
        fields = ['name', 'price', 'diet_type', 'category', 'description', 'is_available']
        widgets = {
            'description': forms.Textarea(attrs={'rows': 3}),
        }


class CafeOrderForm(forms.ModelForm):
    class Meta:
        model = CafeOrder
        fields = ['customer_name', 'table_number', 'menu_item', 'quantity', 'status']
