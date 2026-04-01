from django.shortcuts import render
from rest_framework import generics
from .models import Product
from .serializer import ProdcuctSerializer

# Create your views here.
class ProductListCreateView(generics.ListCreateAPIView):
    queryset=Product.objects.all()
    serializer_class=ProdcuctSerializer

class ProductDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset=Product.objects.all()
    serializer_class=ProdcuctSerializer

def product_page(request):
    products = Product.objects.all()
    return render(request, 'product_list.html', {'products': products})

def home(request):
    return render(request, 'home.html')