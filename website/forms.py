from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm

from .models import Repository


class SignUpForm(UserCreationForm):
    """Sign up form. UserCreationForm already checks that both passwords match
    and saves the password in hashed form."""
    email = forms.EmailField(required=True)
    first_name = forms.CharField(required=True, label='Full name')

    class Meta:
        model = User
        fields = ('first_name', 'username', 'email')

    def clean_email(self):
        email = self.cleaned_data['email']
        if User.objects.filter(email=email).exists():
            raise forms.ValidationError('This email is already registered.')
        return email


class RepositoryForm(forms.ModelForm):
    class Meta:
        model = Repository
        fields = ['name', 'description', 'language', 'readme']
        widgets = {'readme': forms.Textarea(attrs={'rows': 6})}

    def clean_name(self):
        name = self.cleaned_data['name']
        if ' ' in name:
            raise forms.ValidationError('Repository name cannot contain spaces. Use hyphens instead.')
        return name
