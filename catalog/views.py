from django.shortcuts import render
from .models import Product
from django.http import HttpResponse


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


def sitemap(request):

    xml = """<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">

    <url>
        <loc>https://your-domain.com/</loc>
    </url>

    <url>
        <loc>https://your-domain.com/catalog/</loc>
    </url>

</urlset>
"""

    return HttpResponse(
        xml,
        content_type='application/xml'
    )