from django.shortcuts import render
from testapp.forms import addItms

# Create your views here.
def home_page(req):
    return render(req, 'testapp/home.html')

def add_items(req):
    form = addItms()
    resp = render(req, 'testapp/add_items.html',context={"form": form})
    if req.method == "POST":
        for n in req:
            print(n)
        form = addItms(req.POST)
        if form.is_valid():
            name = form.cleaned_data['name']
            price = form.cleaned_data['price']    
            resp.set_cookie(name, price)
    return resp
            

def show_items(req):
    resp = render(req, 'testapp/results.html')
    return resp
