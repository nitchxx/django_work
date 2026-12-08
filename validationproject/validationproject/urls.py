from django.urls import path
from formvalidation import views
urlpatterns = [
  path('', views.greeting)
]
