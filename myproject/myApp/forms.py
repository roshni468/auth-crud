from django import forms
from .models import *

class CompanyForm(forms.ModelForm):
    class Meta:
        model = CompanyModel
        fields = ['company_name', 'location', 'contact']

