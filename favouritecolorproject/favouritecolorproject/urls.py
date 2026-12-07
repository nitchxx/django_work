from django.urls import path
from colorselect import views
urlpatterns = [
  path('', views.greeting)
]