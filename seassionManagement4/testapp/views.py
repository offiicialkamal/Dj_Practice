from django.shortcuts import render
from .forms import addItms

# Create your views here.
def home_page(req):
    return render(req, 'testapp/home.html')

def add_items(req):
    form = addItms()
    resp = render(req, 'testapp/add_items.html',context={"form": form})
    if req.method == "POST":
        form = addItms(req.POST)
        if form.is_valid():
            

def show_items(req):
    resp = render(req, 'testapp/results.html')
    return resp
