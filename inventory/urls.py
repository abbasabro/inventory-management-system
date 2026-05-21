
from django.urls import path
from .views import product_listing

urlpatterns = [
    path('products/', product_listing , name='product_listing'),
]
