"""Package: warehouse - WareHouse, Shelf, StockItem"""
from django.db import models

from .book import Book


class WareHouse(models.Model):
    """WareHouse: id, location, name, capacity"""
    location = models.CharField(max_length=255)
    name = models.CharField(max_length=255)
    capacity = models.FloatField(default=0)


class Shelf(models.Model):
    """Shelf: id, row, level, categoryCode - composition WareHouse 1 : 1..*"""
    row = models.IntegerField()
    level = models.IntegerField()
    category_code = models.CharField(max_length=50)
    warehouse = models.ForeignKey(WareHouse, on_delete=models.CASCADE, related_name='shelves')


class StockItem(models.Model):
    """StockItem: id, quantity, status - aggregation Shelf 1 : 0..*"""
    quantity = models.IntegerField(default=0)
    status = models.CharField(max_length=50, default='AVAILABLE')
    shelf = models.ForeignKey(Shelf, on_delete=models.CASCADE, related_name='stock_items')
    book = models.ForeignKey(Book, on_delete=models.CASCADE, related_name='stock_items')
