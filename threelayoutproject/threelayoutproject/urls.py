from django.contrib import admin
from django.urls import path
from pages import views
urlpatterns = [
    path('', views.home ,name = 'home'),
    path('about-us/', views.aboutUs, name = 'about'),
    path('contact-us/', views.contactUs, name = 'contact')
]