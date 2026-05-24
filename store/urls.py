from django.urls import path
from . import views

urlpatterns = [

    # HOME PAGE
    path('', views.home, name='home'),

    # PRODUCT DETAIL PAGE
    path(
        'product/<int:id>/',
        views.product_detail,
        name='product_detail'
    ),

    # CART PAGE
    path('cart/', views.cart, name='cart'),

    # ADD TO CART
    path(
        'add-to-cart/<int:id>/',
        views.add_to_cart,
        name='add_to_cart'
    ),
]