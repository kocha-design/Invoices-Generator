# accounts/forms.py
from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from .models import Profile


class RegisterForm(UserCreationForm):
    email = forms.EmailField(required=True)
    account_type = forms.ChoiceField(choices=Profile.ACCOUNT_TYPES, initial='freelancer')
    company_name = forms.CharField(max_length=200, required=False)

    class Meta:
        model = User
        fields = ('username', 'email', 'password1', 'password2')

    def save(self, commit=True):
        user = super().save(commit=False)
        user.email = self.cleaned_data['email']
        if commit:
            user.save()
            profile = user.profile
            profile.account_type = self.cleaned_data['account_type']
            profile.company_name = self.cleaned_data['company_name']
            profile.save()
        return user


class ProfileForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = [
            'account_type', 'company_name', 'company_logo',
            'company_address', 'company_phone', 'company_email', 'tax_id',
        ]
        widgets = {
            'company_address': forms.Textarea(attrs={'rows': 3}),
        }