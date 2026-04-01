from django.urls import path
from .views import cart_page, add_to_cart

urlpatterns = [
    path('', cart_page, name='cart'),
    path('add/<int:product_id>/', add_to_cart, name='add-to-cart'),
]