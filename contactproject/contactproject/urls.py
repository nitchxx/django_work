from django.urls import path
from information import views
urlpatterns = [
  path('', views.greeting)
]