# invoices/forms.py
from django import forms
from .models import Client, Invoice, InvoiceItem


class ClientForm(forms.ModelForm):
    class Meta:
        model = Client
        fields = ['name', 'email', 'phone', 'address', 'tax_id']
        widgets = {
            'address': forms.Textarea(attrs={'rows': 3}),
        }


class InvoiceForm(forms.ModelForm):
    # Tunabadilisha template_used kuwa ChoiceField
    TEMPLATE_CHOICES = [
        ('default', 'Classic (Free)'),
        ('premium', 'Premium (Pro)'),
    ]
    template_used = forms.ChoiceField(
        choices=TEMPLATE_CHOICES, 
        widget=forms.Select(attrs={'class': 'form-control'})
    )

    class Meta:
        model = Invoice
        fields = ['client', 'issue_date', 'due_date', 'status',
                  'template_used', 'tax_rate', 'discount', 'currency', 'notes']
        widgets = {
            'issue_date': forms.DateInput(attrs={'type': 'date'}),
            'due_date': forms.DateInput(attrs={'type': 'date'}),
            'notes': forms.Textarea(attrs={'rows': 3}),
        }

    def __init__(self, *args, **kwargs):
        user = kwargs.pop('user', None)
        super().__init__(*args, **kwargs)
        if user:
            self.fields['client'].queryset = Client.objects.filter(user=user)
            
            # Kama mtumiaji si premium, ficha au zuia premium
            if not user.profile.is_premium:
                # Tunamfanya asiweze kuchagua premium kwa sasa (tutaongeza ujumbe kwenye template)
                self.fields['template_used'].choices = [('default', 'Classic (Free)')]