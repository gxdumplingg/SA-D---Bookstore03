"""View layer - Auth, Home, Cart, Orders"""
from .auth_views import login_view, register_view, logout_view
from .home_views import home_view
from .cart_views import cart_view, cart_add_ajax_view, checkout_view
from .order_views import orders_view, order_detail_view, order_qr_view, order_qr_confirm_view
from .profile_views import profile_view, profile_edit_view, order_tracking_view

__all__ = [
    "login_view", "register_view", "logout_view",
    "home_view",
    "cart_view", "cart_add_ajax_view", "checkout_view",
    "orders_view", "order_detail_view", "order_qr_view", "order_qr_confirm_view",
    "profile_view", "profile_edit_view", "order_tracking_view",
]
