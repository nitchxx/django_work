from django.urls import path
from . import views

urlpatterns = [
    path('create_product', views.create_product, name='createproductapi'),
    path('list_products', views.list_products, name='retrieveproductapi'),
    path('<int:pk>/update_product', views.update_product, name='updateproductapi'),
    path('<int:pk>/delete_product', views.delete_product, name='deleteproductapi'),
]