from django import forms
class MovieSelector(forms.Form):
    moviename = forms.CharField(widget=forms.TextInput)
    release_year = forms.IntegerField(widget=forms.NumberInput)