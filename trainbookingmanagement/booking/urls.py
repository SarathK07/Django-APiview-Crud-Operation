from django.urls import path
from booking import views



urlpatterns=[
    path('home/',views.home,name="home")
]