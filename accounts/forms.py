from django import forms
from .models import AccountRequest, PayPalRequest, PerfectMoneyRequest

# Common field styling
FIELD_ATTRS = {
    'class': 'w-full px-4 py-2 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-emerald-600 bg-gray-50 dark:bg-gray-800 dark:border-gray-600 dark:text-white'
}

SELECT_ATTRS = {
    'class': 'w-full px-4 py-2 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-emerald-600 bg-gray-50 dark:bg-gray-800 dark:border-gray-600 dark:text-white'
}

TEXTAREA_ATTRS = {
    'class': 'w-full px-4 py-2 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-emerald-600 bg-gray-50 dark:bg-gray-800 dark:border-gray-600 dark:text-white',
    'rows': 4
}


class AccountRequestForm(forms.ModelForm):
    class Meta:
        model = AccountRequest
        fields = [
            'full_name', 'email', 'phone', 'platform',
            'preferred_username', 'niche', 'description',
            'website', 'instagram', 'experience'
        ]
        widgets = {
            'full_name': forms.TextInput(attrs={**FIELD_ATTRS, 'placeholder': 'Enter your full name'}),
            'email': forms.EmailInput(attrs={**FIELD_ATTRS, 'placeholder': 'your.email@example.com'}),
            'phone': forms.TextInput(attrs={**FIELD_ATTRS, 'placeholder': '+1 (555) 123-4567'}),
            'platform': forms.Select(attrs={**SELECT_ATTRS}),
            'preferred_username': forms.TextInput(attrs={**FIELD_ATTRS, 'placeholder': 'Your desired username'}),
            'niche': forms.TextInput(attrs={**FIELD_ATTRS, 'placeholder': 'e.g., Gaming, Beauty, Education'}),
            'description': forms.Textarea(attrs={**TEXTAREA_ATTRS, 'placeholder': 'Describe your content idea'}),
            'website': forms.URLInput(attrs={**FIELD_ATTRS, 'placeholder': 'https://yourwebsite.com (optional)'}),
            'instagram': forms.TextInput(attrs={**FIELD_ATTRS, 'placeholder': '@yourinstagram (optional)'}),
            'experience': forms.Select(attrs={**SELECT_ATTRS}),
        }


class PayPalRequestForm(forms.ModelForm):
    class Meta:
        model = PayPalRequest
        fields = [
            'full_name', 'email', 'phone', 'account_type',
            'business_name', 'country', 'currency',
            'description', 'website'
        ]
        widgets = {
            'full_name': forms.TextInput(attrs={**FIELD_ATTRS, 'placeholder': 'Enter your full name'}),
            'email': forms.EmailInput(attrs={**FIELD_ATTRS, 'placeholder': 'your.email@example.com'}),
            'phone': forms.TextInput(attrs={**FIELD_ATTRS, 'placeholder': '+1 (555) 123-4567'}),
            'account_type': forms.Select(attrs={**SELECT_ATTRS}),
            'business_name': forms.TextInput(attrs={**FIELD_ATTRS, 'placeholder': 'Your business name (if applicable)'}),
            'country': forms.TextInput(attrs={**FIELD_ATTRS, 'placeholder': 'Your country'}),
            'currency': forms.TextInput(attrs={**FIELD_ATTRS, 'placeholder': 'USD, EUR, GBP, etc.'}),
            'description': forms.Textarea(attrs={**TEXTAREA_ATTRS, 'placeholder': 'Why do you need this PayPal account?'}),
            'website': forms.URLInput(attrs={**FIELD_ATTRS, 'placeholder': 'https://yourwebsite.com (optional)'}),
        }


class PerfectMoneyRequestForm(forms.ModelForm):
    class Meta:
        model = PerfectMoneyRequest
        fields = [
            'full_name', 'email', 'phone', 'service_type',
            'amount', 'crypto_type', 'wallet_address',
            'description', 'preferred_payment'
        ]
        widgets = {
            'full_name': forms.TextInput(attrs={**FIELD_ATTRS, 'placeholder': 'Enter your full name'}),
            'email': forms.EmailInput(attrs={**FIELD_ATTRS, 'placeholder': 'your.email@example.com'}),
            'phone': forms.TextInput(attrs={**FIELD_ATTRS, 'placeholder': '+1 (555) 123-4567'}),
            'service_type': forms.Select(attrs={**SELECT_ATTRS}),
            'amount': forms.NumberInput(attrs={**FIELD_ATTRS, 'placeholder': 'Amount in USD', 'step': '0.01'}),
            'crypto_type': forms.Select(attrs={**SELECT_ATTRS}),
            'wallet_address': forms.TextInput(attrs={**FIELD_ATTRS, 'placeholder': 'Your wallet address (if applicable)'}),
            'description': forms.Textarea(attrs={**TEXTAREA_ATTRS, 'placeholder': 'Details about your request'}),
            'preferred_payment': forms.Select(attrs={**SELECT_ATTRS}),
        }
