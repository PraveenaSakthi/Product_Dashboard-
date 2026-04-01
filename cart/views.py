from django.shortcuts import render, redirect
from .models import Cart
from product.models import Product

def cart_page(request):
    cart_items = Cart.objects.all()

    total_items = cart_items.count()
    total_price = sum(item.Item_price for item in cart_items)

    context = {
        'cart_items': cart_items,
        'total_items': total_items,
        'total_price': total_price
    }

    return render(request, 'cart.html', context)


def add_to_cart(request, product_id):
    product = Product.objects.get(id=product_id)

    Cart.objects.create(
        Item_name=product.title,
        Item_price=product.price,
        Item_img=product.image
    )

    return redirect('cart')