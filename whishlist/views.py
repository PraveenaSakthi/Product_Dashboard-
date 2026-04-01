from django.shortcuts import render

def wishlist_page(request):
    context = {}
    return render(request, 'wishlist.html', context)

