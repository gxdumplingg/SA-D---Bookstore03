"""Package: order - OrderStatus, Order, OrderDetail"""
from django.db import models

from .user import Customer
from .book import Book


class OrderStatus(models.Model):
    """OrderStatus: id, code, description"""
    code = models.CharField(max_length=50)
    description = models.CharField(max_length=255)

    def __str__(self):
        return self.code


class Order(models.Model):
    """Order: id, orderDate, status, note"""
    order_date = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=50, default='PENDING')
    note = models.TextField(blank=True)
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE, related_name='orders')
    order_status = models.ForeignKey(OrderStatus, on_delete=models.SET_NULL, null=True, blank=True)


class OrderDetail(models.Model):
    """OrderDetail: id, quantity, unitprice, discount - composition Order 1 : 0..* OrderDetail"""
    quantity = models.IntegerField()
    unit_price = models.FloatField()
    discount = models.FloatField(default=0)
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name='details')
    book = models.ForeignKey(Book, on_delete=models.CASCADE)
