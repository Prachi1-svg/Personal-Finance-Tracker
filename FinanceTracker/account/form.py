from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from .models import Finance

class RegistrationForm(UserCreationForm):
    email=forms.EmailField(required=True)

class Meta:
    model=User
    fields= ['username','email','password1','password2']


class FinanceForm(forms.ModelForm):
    class Meta:
        model = Finance
        fields = ["income", "rent", "grocery", "shopping", "traveling", "light_bill", "others"]
        widgets = {
            'income': forms.NumberInput(attrs={'class': 'form-control'}),
            'rent': forms.NumberInput(attrs={'class': 'form-control'}),
            'grocery': forms.NumberInput(attrs={'class': 'form-control'}),
            'shopping': forms.NumberInput(attrs={'class': 'form-control'}),
            'traveling': forms.NumberInput(attrs={'class': 'form-control'}),
            'light_bill': forms.NumberInput(attrs={'class': 'form-control'}),
            'others': forms.NumberInput(attrs={'class': 'form-control'}),
        }