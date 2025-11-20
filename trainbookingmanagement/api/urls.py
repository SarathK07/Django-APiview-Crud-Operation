from django.urls import path
from api import views
from api.views import PassengerApiView,PassengerDetailApiView

urlpatterns = [
    path('passengerhome/',views.passengerhome),
    path('passenger/<int:pk>/',views.DetailView),
    path('PassengerApiView/',PassengerApiView.as_view()),
    path('PassengerDetailApiView/<int:pk>/',PassengerDetailApiView.as_view()),

    
]