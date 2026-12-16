from django.contrib import admin
from django.urls import path
from authentication import views

urlpatterns = [
       path('',views.signup_page,name='signup'),
       path('login/',views.login_page,name='login'),
       path('pagevisit/',views.pagevisit,name='page_visit'),
       path('logout/', views.logout_view,name='logout')
]
