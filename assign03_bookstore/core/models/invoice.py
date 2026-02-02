"""Package: invoice - Invoice"""
from django.db import models

from .order import Order


class Invoice(models.Model):
    """Invoice: id, taxcode, companyname, issued"""
    tax_code = models.CharField(max_length=50)
    company_name = models.CharField(max_length=255)
    issued = models.DateField()
    order = models.OneToOneField(Order, on_delete=models.CASCADE, related_name='invoice', null=True, blank=True)
