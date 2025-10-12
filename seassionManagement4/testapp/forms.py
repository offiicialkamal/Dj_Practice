from django import forms

class addItms(forms.Form):
    name = forms.CharField(max_length=30)
    price = forms.IntegerField()
    