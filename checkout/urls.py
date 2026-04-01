from django.urls import path
from .views import checkout_page, place_order, success_page

urlpatterns = [
    path('', checkout_page, name='checkout'),
    path('place-order/', place_order, name='place-order'),
    path('success/', success_page, name='success'),
]