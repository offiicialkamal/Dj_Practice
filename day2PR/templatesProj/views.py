from django.shortcuts import render, HttpResponse

def home_view(req):
    my_dict = {
        
    }
    return render(req, 'home_page/home_page.html', my_dict)

# Create your views here.
