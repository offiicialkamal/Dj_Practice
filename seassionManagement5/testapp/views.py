from django.shortcuts import render
from . import forms
# Create your views here.

def home_view(req):
    return render(req, 'index.html')

def age_view(req):
    form = forms.age_form()
    if req.method == 'POST':
        form = forms.age_form(req.POST)

    return render(req, 'testapp/age.html', context={'form': form})