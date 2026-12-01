from django import forms
from django.contrib.auth.models import User
from .models import UserProfile


class UserRegisterForm(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput(attrs={
        'class': 'w-full px-4 py-2.5 rounded-lg border border-slate-300 focus:ring-2 focus:ring-blue-500 focus:outline-none transition',
        'placeholder': 'Create a secure password'
    }))
    confirm_password = forms.CharField(widget=forms.PasswordInput(attrs={
        'class': 'w-full px-4 py-2.5 rounded-lg border border-slate-300 focus:ring-2 focus:ring-blue-500 focus:outline-none transition',
        'placeholder': 'Confirm your password'
    }))
    phone = forms.CharField(required=False, widget=forms.TextInput(attrs={
        'class': 'w-full px-4 py-2.5 rounded-lg border border-slate-300 focus:ring-2 focus:ring-blue-500 focus:outline-none transition',
        'placeholder': '+1 (555) 000-0000'
    }))
    target_role = forms.CharField(required=False, widget=forms.TextInput(attrs={
        'class': 'w-full px-4 py-2.5 rounded-lg border border-slate-300 focus:ring-2 focus:ring-blue-500 focus:outline-none transition',
        'placeholder': 'e.g. Full Stack Developer, Data Scientist'
    }))

    class Meta:
        model = User
        fields = ['username', 'email', 'first_name', 'last_name']
        widgets = {
            'username': forms.TextInput(attrs={'class': 'w-full px-4 py-2.5 rounded-lg border border-slate-300 focus:ring-2 focus:ring-blue-500 focus:outline-none transition', 'placeholder': 'username'}),
            'email': forms.EmailInput(attrs={'class': 'w-full px-4 py-2.5 rounded-lg border border-slate-300 focus:ring-2 focus:ring-blue-500 focus:outline-none transition', 'placeholder': 'you@example.com'}),
            'first_name': forms.TextInput(attrs={'class': 'w-full px-4 py-2.5 rounded-lg border border-slate-300 focus:ring-2 focus:ring-blue-500 focus:outline-none transition', 'placeholder': 'John'}),
            'last_name': forms.TextInput(attrs={'class': 'w-full px-4 py-2.5 rounded-lg border border-slate-300 focus:ring-2 focus:ring-blue-500 focus:outline-none transition', 'placeholder': 'Doe'}),
        }

    def clean(self):
        cleaned_data = super().clean()
        p1 = cleaned_data.get('password')
        p2 = cleaned_data.get('confirm_password')
        if p1 and p2 and p1 != p2:
            self.add_error('confirm_password', 'Passwords do not match.')
        return cleaned_data


class UserProfileForm(forms.ModelForm):
    first_name = forms.CharField(required=False, widget=forms.TextInput(attrs={'class': 'w-full px-4 py-2 rounded-lg border border-slate-300'}))
    last_name = forms.CharField(required=False, widget=forms.TextInput(attrs={'class': 'w-full px-4 py-2 rounded-lg border border-slate-300'}))
    email = forms.EmailField(required=False, widget=forms.EmailInput(attrs={'class': 'w-full px-4 py-2 rounded-lg border border-slate-300'}))

    class Meta:
        model = UserProfile
        fields = ['phone', 'target_role', 'gemini_api_key']
        widgets = {
            'phone': forms.TextInput(attrs={'class': 'w-full px-4 py-2 rounded-lg border border-slate-300', 'placeholder': '+1 (555) 000-0000'}),
            'target_role': forms.TextInput(attrs={'class': 'w-full px-4 py-2 rounded-lg border border-slate-300', 'placeholder': 'Target Role / Job Title'}),
            'gemini_api_key': forms.PasswordInput(render_value=True, attrs={'class': 'w-full px-4 py-2 rounded-lg border border-slate-300', 'placeholder': 'AIzaSy...'}),
        }
