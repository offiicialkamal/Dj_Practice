from django.shortcuts import render

# Create your views here.
def page_count_view(req):
    print(" Cookies from the client : ", req.COOKIES)
    count = int(req.COOKIES.get('count', 0))
    count += 1
    res = render(req, "testapp/page.html", {'count': count})
    res.set_cookie('count', count)
    print(res)
    return res