from django import forms
from .models import books
class BooksAddForm(forms.ModelForm):
    class Meta:
        model = books
        fields = '__all__'