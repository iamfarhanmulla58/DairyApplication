from django import forms

from .models import MilkCollectionRecord


class MilkCollectionForm(forms.ModelForm):
    class Meta:
        model = MilkCollectionRecord
        fields = [
            'farmer_id',
            'farmer_name',
            'animal_type',
            'shift',
            'collection_date',
            'milk_liters',
            'fat',
            'snf',
            'rate_per_liter',
        ]
        widgets = {
            'farmer_id': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Example: F-1001'}),
            'farmer_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Farmer name'}),
            'animal_type': forms.Select(attrs={'class': 'form-control'}),
            'shift': forms.Select(attrs={'class': 'form-control'}),
            'collection_date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'milk_liters': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01', 'placeholder': 'Milk in liters'}),
            'fat': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01', 'placeholder': 'Fat %'}),
            'snf': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01', 'placeholder': 'SNF %'}),
            'rate_per_liter': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01', 'placeholder': 'Rate per liter'}),
        }
