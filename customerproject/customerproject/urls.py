from django.urls import path
from customer import views

urlpatterns = [
    path('', views.greeting, name='greeting'),
    path('customerall/', views.customerlist, name='customerlist'),
    path('filteredcustomer/', views.customerdata, name='filteredcustomer'),
]