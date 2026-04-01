from django.urls import path
from .views import wishlist_page

urlpatterns = [
    path('', wishlist_page, name='wishlist'),
]
