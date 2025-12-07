from django.urls import path
from . import views

app_name = 'orders'

urlpatterns = [
    path('cart/add/', views.add_to_cart_view, name='cart_add'),
    path('cart/update/', views.update_cart_view, name='cart_update'),
    path('cart/remove/', views.remove_from_cart_view, name='cart_remove'),
    path('cart/', views.cart_view, name='cart'),
    path('checkout/', views.checkout_view, name='checkout'),
    path('thank-you/<int:order_id>/', views.thank_you_view, name='thank_you'),
]

