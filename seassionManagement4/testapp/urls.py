from django.urls import path
from .views import home_page, add_items, show_items

urlpatterns = [
    path("home/", home_page),
    path("add_items/", add_items),
    path("show_items/", show_items)
]