"""Package: voucher - Voucher, VoucherDetail"""
from django.db import models

from .order import Order


class Voucher(models.Model):
    """Voucher: id, stDate, endDate, discounttype, percentdiscount, condition"""
    st_date = models.DateTimeField()
    end_date = models.DateTimeField()
    discount_type = models.CharField(max_length=50)
    percent_discount = models.FloatField(default=0)
    condition = models.TextField(blank=True)


class VoucherDetail(models.Model):
    """VoucherDetail: id, quantity - composition Voucher, aggregation Order"""
    quantity = models.IntegerField(default=1)
    voucher = models.ForeignKey(Voucher, on_delete=models.CASCADE, related_name='details')
    order = models.ForeignKey(Order, on_delete=models.SET_NULL, null=True, blank=True, related_name='voucher_details')
