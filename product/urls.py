# from django.contrib import admin
# from django.urls import path
# from .views import ProductListCreateView, ProductDetailView

# urlpatterns = [
#     path('',ProductListCreateView.as_view(), name='Product-List'),
#     path('product/<int:pk>/',ProductDetailView.as_view(), name='Product-detail')


# ]

from django.urls import path
from .views import home, product_page

urlpatterns = [
    path('', home, name='home'),
    path('products/', product_page, name='product-page'),
]