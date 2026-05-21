from django.shortcuts import render
from .models import Product
# Create your views here.

def product_listing(request):
    products= Product.objects.all()
    context = {
        'data': products
    }
    return render(request,'inventory/product_listing.html',context=context)

