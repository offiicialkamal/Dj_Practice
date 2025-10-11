from zoneinfo import reset_tzpath
from django.shortcuts import render

# Create your views here.
def name_view(req):
    return render(req, 'testApp/name.html')

def age_view(req):
    for content in req:
        print(content)
        
    name = req.GET['name']
    resp = render(req, 'testApp/age.html', context={'name': name})
    resp.set_cookie('name', name)
    return resp
    
def friend_view(req):
    name = req.COOKIES.get('name')
    age = req.GET['age']
    resp = render(req, 'testApp/friend.html', context={'name':name, 'age': age})
    resp.set_cookie('age', age)
    return resp

def results_view(req):
    name = req.COOKIES.get('name')
    age =  req.COOKIES.get('age')
    friend = req.GET['friend']
    resp = render(req, 'testApp/results.html', context={'name': name, 'age':  age, 'friend': friend})
    return  resp

