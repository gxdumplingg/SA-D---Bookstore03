"""Package: shipment - ShippingMethod, Carrier, Shipment"""
from django.db import models

from .order import Order


class ShippingMethod(models.Model):
    """ShippingMethod: id, name, baseFee"""
    name = models.CharField(max_length=100)
    base_fee = models.FloatField(default=0)


class Carrier(models.Model):
    """Carrier: id, name, hotline"""
    name = models.CharField(max_length=255)
    hotline = models.CharField(max_length=50, blank=True)


class Shipment(models.Model):
    """Shipment: id, trackingNumber, weight, estimatedDelivery, shippingFee"""
    tracking_number = models.CharField(max_length=255)
    weight = models.FloatField(default=0)
    estimated_delivery = models.DateTimeField(null=True, blank=True)
    shipping_fee = models.FloatField(default=0)
    shipping_method = models.ForeignKey(
        ShippingMethod, on_delete=models.CASCADE, related_name='shipments'
    )
    carrier = models.ForeignKey(
        Carrier, on_delete=models.SET_NULL, null=True, blank=True, related_name='shipments'
    )
    order = models.OneToOneField(
        Order, on_delete=models.SET_NULL, null=True, blank=True, related_name='shipment'
    )
