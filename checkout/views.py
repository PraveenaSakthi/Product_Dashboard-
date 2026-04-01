# checkout/views.py

from django.shortcuts import render, redirect
from cart.models import Cart


def checkout_page(request):
    cart_items = Cart.objects.all()

    total_items = cart_items.count()
    total_price = sum(item.Item_price for item in cart_items)

    context = {
        'cart_items': cart_items,
        'total_items': total_items,
        'total_price': total_price
    }

    return render(request, 'checkout.html', context)


def place_order(request):
    if request.method == 'POST':
        Cart.objects.all().delete()
        return redirect('success')

    return redirect('checkout')


def success_page(request):
    return render(request, 'success.html')
