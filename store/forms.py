from django import forms
from django.contrib.auth.models import User
from .models import Order

class RegisterForm(forms.Form):
    name     = forms.CharField(max_length=100, widget=forms.TextInput(attrs={'class':'form-input','placeholder':'Rahul Sharma'}))
    email    = forms.EmailField(widget=forms.EmailInput(attrs={'class':'form-input','placeholder':'you@example.com'}))
    password = forms.CharField(min_length=6, widget=forms.PasswordInput(attrs={'class':'form-input','placeholder':'Min 6 characters'}))
    confirm  = forms.CharField(widget=forms.PasswordInput(attrs={'class':'form-input','placeholder':'Repeat password'}))

    def clean(self):
        cleaned = super().clean()
        if cleaned.get('password') != cleaned.get('confirm'):
            raise forms.ValidationError("Passwords do not match")
        return cleaned

    def clean_email(self):
        email = self.cleaned_data['email']
        if User.objects.filter(email=email).exists():
            raise forms.ValidationError("Email already registered")
        return email

class LoginForm(forms.Form):
    email    = forms.EmailField(widget=forms.EmailInput(attrs={'class':'form-input','placeholder':'you@example.com'}))
    password = forms.CharField(widget=forms.PasswordInput(attrs={'class':'form-input','placeholder':'Enter your password'}))

class CheckoutForm(forms.Form):
    sh_name   = forms.CharField(label="Full name", max_length=200, widget=forms.TextInput(attrs={'class':'form-input','placeholder':'Rahul Sharma'}))
    sh_street = forms.CharField(label="Street address", max_length=300, widget=forms.TextInput(attrs={'class':'form-input','placeholder':'123 MG Road, Sector 5'}))
    sh_city   = forms.CharField(label="City", max_length=100, widget=forms.TextInput(attrs={'class':'form-input','placeholder':'Delhi'}))
    sh_state  = forms.CharField(label="State", max_length=100, widget=forms.TextInput(attrs={'class':'form-input','placeholder':'Delhi'}))
    sh_zip    = forms.CharField(label="PIN code", max_length=20, widget=forms.TextInput(attrs={'class':'form-input','placeholder':'110001'}))
    payment_method = forms.ChoiceField(
        choices=[('Cash on Delivery','Cash on Delivery'), ('UPI','UPI / Online')],
        widget=forms.RadioSelect, initial='Cash on Delivery'
    )

class ProductForm(forms.Form):
    name        = forms.CharField(max_length=200, widget=forms.TextInput(attrs={'class':'form-input','placeholder':'Product name'}))
    description = forms.CharField(widget=forms.Textarea(attrs={'class':'form-input','rows':3,'placeholder':'Describe the product…'}))
    price       = forms.DecimalField(max_digits=10, decimal_places=2, widget=forms.NumberInput(attrs={'class':'form-input','placeholder':'999'}))
    stock       = forms.IntegerField(widget=forms.NumberInput(attrs={'class':'form-input','placeholder':'50'}))
    category_name = forms.CharField(max_length=100, widget=forms.TextInput(attrs={'class':'form-input','placeholder':'Electronics, Clothing…'}))
    image       = forms.ImageField(required=False, widget=forms.FileInput(attrs={'class':'form-input'}))
