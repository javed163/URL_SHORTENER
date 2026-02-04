from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import ShortURL
from django.utils import timezone
from datetime import timedelta
import re


class UserRegisterForm(UserCreationForm):
    """Form for user registration"""
    email = forms.EmailField(required=True)
    
    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2']


class URLShortenForm(forms.ModelForm):
    """Form for shortening URLs"""
    custom_key = forms.CharField(
        max_length=20,
        required=False,
        help_text="Optional custom short key (letters and numbers only)"
    )
    expires_in_days = forms.IntegerField(
        min_value=1,
        max_value=365,
        initial=365,
        help_text="Number of days until URL expires (1-365)"
    )
    
    class Meta:
        model = ShortURL
        fields = ['original_url']
        widgets = {
            'original_url': forms.URLInput(attrs={
                'class': 'form-control',
                'placeholder': 'https://example.com/very-long-url',
                'required': True,
            })
        }
    
    def clean_custom_key(self):
        """Validate custom key"""
        custom_key = self.cleaned_data.get('custom_key')
        if custom_key:
            # Only allow alphanumeric characters
            if not re.match(r'^[a-zA-Z0-9]+$', custom_key):
                raise forms.ValidationError("Custom key can only contain letters and numbers.")
            
            # Check if custom key already exists
            if ShortURL.objects.filter(custom_key=custom_key).exists():
                raise forms.ValidationError("This custom key is already taken.")
        
        return custom_key
    
    def save(self, commit=True, user=None):
        """Save the form with user and expiration date"""
        instance = super().save(commit=False)
        if user:
            instance.user = user
        
        # Set custom key if provided
        custom_key = self.cleaned_data.get('custom_key')
        if custom_key:
            instance.custom_key = custom_key
        
        # Set expiration date
        expires_in_days = self.cleaned_data.get('expires_in_days', 365)
        instance.expires_at = timezone.now() + timedelta(days=expires_in_days)
        
        if commit:
            instance.save()
        
        return instance

    def clean_original_url(self):
        """Additional validation for original URL can be added here"""
        original_url = self.cleaned_data.get('original_url')
        # Example: Ensure URL starts with http or https
        if not re.match(r'^(http|https)://', original_url):
            raise forms.ValidationError("URL must start with http:// or https://")
        return original_url
    
class URLEditForm(forms.ModelForm):
    """Form for editing URLs"""
    class Meta:
        model = ShortURL
        fields = ['original_url', 'expires_at', 'is_active']
        widgets = {
            'expires_at': forms.DateTimeInput(attrs={'type': 'datetime-local'}),
            'original_url': forms.URLInput(attrs={
                'class': 'form-control',}),
        }