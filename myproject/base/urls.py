
from django.urls import path
from .import views

urlpatterns=[
    path('',views.home,name='home'),
    path('add_products',views.add_products,name='add_products'),
    path('cart',views.cart,name='cart'),
    path('addtocart/<int:pk>',views.addtocart,name='addtocart'),
]