from django.shortcuts import render
from .models import Product


def home(request):
    return render(request, 'home.html')


def catalog(request):
    products = Product.objects.order_by('-created_at')

    return render(
        request,
        'catalog.html',
        {
            'products': products
        }
    )