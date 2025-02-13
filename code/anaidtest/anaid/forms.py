from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django import forms
from django import forms
from django.forms import ModelForm, ModelChoiceField
from .models import *
from django.db import transaction


class UserForm(UserCreationForm):
    first_name = forms.CharField()
    last_name  = forms.CharField()
    email      = forms.EmailField()

    password1  =  forms.CharField(
        label  =  ("Password"),
        strip  = False,
        widget = forms.PasswordInput,
    )

    password2 = forms.CharField(
        label  = ("Confirm Password"),
        widget = forms.PasswordInput,
        strip  = False,
    )

    class Meta:
        model      = User
        
        fields     = (
            'first_name',
            'last_name',  
            'email', 
            'password1',
            'password2' 
            )

        help_texts = {
            'first_name': None,
            'last_name':  None,
            'email':      None,
            'password1' : None,
            'password2' : None,
        }

# class UserSignupForm(UserCreationForm):
#     email = forms.EmailField(required=True, widget=forms.EmailInput(attrs={"placeholder": "Email"}))
#     first_name = forms.CharField(max_length=30, widget=forms.TextInput(attrs={"placeholder": "First Name"}))
#     last_name = forms.CharField(max_length=30, widget=forms.TextInput(attrs={"placeholder": "Last Name"}))
#     password1 = forms.CharField(widget=forms.PasswordInput(attrs={"placeholder": "Password"}))
#     password2 = forms.CharField(widget=forms.PasswordInput(attrs={"placeholder": "Confirm Password"}))

#     class Meta(UserCreationForm.Meta):
#         model = User
#         fields = ['first_name', 'last_name', 'email', 'password1', 'password2']

    # @transaction.atomic
    # def save(self, commit=True):
    #     user = super().save(commit=False)
    #     user.username = self.cleaned_data["email"]

    #     if commit:
    #         user.save()
    #     return user


class UserLoginForm(AuthenticationForm):
    def __init__(self, *args, **kwargs):
        super(UserLoginForm, self).__init__(*args, **kwargs)
