from django.urls import path
from greeting import views

urlpatterns = [
    path('', views.gallery, name='gallery'),
    path('contact/', views.contact, name='contact')
]