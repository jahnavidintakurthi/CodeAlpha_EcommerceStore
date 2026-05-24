from django.shortcuts import render, redirect
from .models import Product


# HOME PAGE
def home(request):

    products = Product.objects.all()

    return render(
        request,
        'store/home.html',
        {'products': products}
    )


# PRODUCT DETAILS PAGE
def product_detail(request, id):

    product = Product.objects.get(id=id)

    return render(
        request,
        'store/product_detail.html',
        {'product': product}
    )


# CART PAGE
def cart(request):

    cart = request.session.get('cart', {})

    return render(
        request,
        'store/cart.html',
        {'cart': cart}
    )


# ADD TO CART
def add_to_cart(request, id):

    cart = request.session.get('cart', {})

    if str(id) in cart:
        cart[str(id)] += 1
    else:
        cart[str(id)] = 1

    request.session['cart'] = cart

    return redirect('home')