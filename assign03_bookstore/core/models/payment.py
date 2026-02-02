"""Package: payment - PaymentGateway, Payment, CashPayment, DigitalPayment"""
from django.db import models

from .order import Order


class PaymentGateway(models.Model):
    """PaymentGateway: id, name, apiEndpoint"""
    name = models.CharField(max_length=100)
    api_endpoint = models.URLField()


class Payment(models.Model):
    """Payment: id, amount, currency, statusString"""
    amount = models.FloatField()
    currency = models.CharField(max_length=10, default='VND')
    status_string = models.CharField(max_length=50, default='PENDING')
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name='payments')


class CashPayment(Payment):
    """CashPayment extends Payment: collectorName, collectionDate, cashReceive"""
    collector_name = models.CharField(max_length=255)
    collection_date = models.DateField()
    cash_receive = models.FloatField()


class DigitalPayment(Payment):
    """DigitalPayment extends Payment: transactionRef, gatewayResponse"""
    transaction_ref = models.CharField(max_length=255)
    gateway_response = models.TextField(blank=True)
    payment_gateway = models.ForeignKey(
        PaymentGateway, on_delete=models.SET_NULL, null=True, blank=True
    )
