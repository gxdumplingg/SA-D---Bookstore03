"""Package: cart - Cart, CartItem"""
from django.db import models

from .user import User
from .book import Book


class Cart(models.Model):
    """Cart: id, createDate, lastUpdate, totalitems - aggregation 1 Cart : 0..* CartItem"""
    create_date = models.DateTimeField(auto_now_add=True)
    last_update = models.DateTimeField(auto_now=True)
    total_items = models.IntegerField(default=0)
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='cart', null=True, blank=True)


class CartItem(models.Model):
    """CartItem: id, quantity, addDate, isSelected"""
    quantity = models.IntegerField(default=1)
    add_date = models.DateTimeField(auto_now_add=True)
    is_selected = models.BooleanField(default=True)
    cart = models.ForeignKey(Cart, related_name='items', on_delete=models.CASCADE)
    book = models.ForeignKey(Book, on_delete=models.CASCADE)
