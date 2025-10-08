from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
def index(req):
    my_info_dict = {
        "color": "blue",
        "header": " this is my first header "
    }
    return render(req, 'home_page/index.html', context=my_info_dict)
