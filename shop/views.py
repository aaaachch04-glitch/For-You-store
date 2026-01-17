from django.shortcuts import render

# Create your views here.
from django.shortcuts import render
from .models import Product

def index(request):
    products = Product.objects.all() # جلب كل المنتجات من قاعدة البيانات
    return render(request, 'shop/index.html', {'products': products})