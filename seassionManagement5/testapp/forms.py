from django import forms

class signup_form(forms.ModelForm):
    fname = forms.CharFiel()
    lname = forms.CharField()
    userName = forms.CharField()
    age = forms.IntegerField()
    address = forms.CharField()

class login_form(forms.Form):
    userName = forms.CharField()
    password = forms.PasswordInput()