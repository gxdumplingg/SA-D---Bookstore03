"""URL config cho core app"""
from django.urls import path

from .views import (
    login_view,
    register_view,
    logout_view,
    home_view,
    cart_view,
    cart_add_ajax_view,
    checkout_view,
    orders_view,
    order_detail_view,
    order_qr_view,
    order_qr_confirm_view,
    profile_view,
    profile_edit_view,
    order_tracking_view,
)

urlpatterns = [
    path("", home_view, name="home"),
    path("login/", login_view, name="login"),
    path("register/", register_view, name="register"),
    path("logout/", logout_view, name="logout"),
    path("cart/", cart_view, name="cart"),
    path("cart/add/", cart_add_ajax_view, name="cart_add_ajax"),
    path("checkout/", checkout_view, name="checkout"),
    path("orders/", orders_view, name="orders"),
    path("orders/<int:order_id>/", order_detail_view, name="order_detail"),
    path("orders/<int:order_id>/qr/", order_qr_view, name="order_qr"),
    path("orders/<int:order_id>/qr/confirm/", order_qr_confirm_view, name="order_qr_confirm"),
    path("profile/", profile_view, name="profile"),
    path("profile/edit/", profile_edit_view, name="profile_edit"),
    path("orders/<int:order_id>/tracking/", order_tracking_view, name="order_tracking"),
]
