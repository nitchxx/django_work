from django import forms
class LoginForm(forms.Form):
    name = forms.CharField(widget=forms.TextInput)
    email = forms.CharField(widget=forms.EmailInput)
    number = forms.IntegerField(widget=forms.NumberInput)