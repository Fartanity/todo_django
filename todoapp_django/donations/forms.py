from django import forms
from .models import Donation

from django import forms

class DonationForm(forms.Form):
    name = forms.CharField(max_length=100)
    email = forms.EmailField()
    amount = forms.DecimalField(decimal_places=2, max_digits=10)
