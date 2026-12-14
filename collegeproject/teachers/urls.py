from django.urls import path
from . import views

app_name = 'teachers'

urlpatterns = [
    path('<str:welcome_message>/', views.teacher_list, name='teacher_list'),
]