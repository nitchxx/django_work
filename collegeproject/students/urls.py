from django.urls import path
from . import views

app_name = 'students'

urlpatterns = [
    path('<str:welcome_message>/', views.student_list, name='student_list'),
]