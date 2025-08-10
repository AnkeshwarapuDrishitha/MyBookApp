from django.urls import path
from . import views
urlpatterns = [
    path("index/",views.index),
    path("login/",views.login),
    path("register/",views.register),
    path("cart/",views.cart),
    path("checkout/",views.checkout),
    path("bookviewpage/",views.bookviewpage),
    path("history/",views.history)
]