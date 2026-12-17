from django.contrib import admin
from django.urls import path,include

urlpatterns = [
    path('userapi/', include('user.urls')),
]