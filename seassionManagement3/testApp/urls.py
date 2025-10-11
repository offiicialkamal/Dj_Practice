from django.urls import path
from .views import name_view, age_view, friend_view, results_view

urlpatterns = [
    path("home/", name_view),
    path("age/", age_view),
    path("friend/", friend_view),
    path("results/", results_view),    
]