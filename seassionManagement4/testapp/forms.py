from django import forms

class addItms():
    name = forms.CharField(max_length=30)
    price = forms.IntegerField()
    