from django import forms
from .models import Customer, Estimate, Job, MaterialOrder, Invoice
from datetime import date

# Helper function to get today's date as a string (YYYY-MM-DD) for HTML 'min' attribute
def get_today_date_string():
    """Returns today's date formatted as 'YYYY-MM-DD'."""
    return date.today().strftime('%Y-%m-%d')

# Get today's date once
TODAY_DATE = get_today_date_string()

class CustomerForm(forms.ModelForm):
    class Meta:
        model = Customer
        fields = ['name', 'email', 'phone', 'address', 'notes']

class EstimateForm(forms.ModelForm):
    class Meta:
        model = Estimate
        fields = ['customer', 'summary', 'details', 'amount', 'estimated_date', 'sent']
        
        # Enforce date picker and prevent selection of past dates
        widgets = {
            'estimated_date': forms.DateInput(attrs={
                'type': 'date', 
                'min': TODAY_DATE 
            }),
        }

class JobForm(forms.ModelForm):
    class Meta:
        model = Job
        fields = ['estimate', 'start_date', 'end_date', 'status', 'materials_ordered']
        
        # Enforce date picker and prevent selection of past dates for start and end
        widgets = {
            'start_date': forms.DateInput(attrs={
                'type': 'date',
                'min': TODAY_DATE
            }),
            'end_date': forms.DateInput(attrs={
                'type': 'date',
                'min': TODAY_DATE
            }),
        }

class MaterialOrderForm(forms.ModelForm):
    class Meta:
        model = MaterialOrder
        fields = ['job', 'material_name', 'quantity', 'unit_price']

class InvoiceForm(forms.ModelForm):
    class Meta:
        model = Invoice
        fields = ['job', 'invoice_number', 'due_date', 'total_amount', 'paid']
        
        # Enforce date picker and prevent selection of past dates for due date
        widgets = {
            'due_date': forms.DateInput(attrs={
                'type': 'date',
                'min': TODAY_DATE
            }),
        }