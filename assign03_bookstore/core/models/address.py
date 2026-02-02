"""Package: address - Address, PhoneNumber, CustomerStatistics"""
from django.db import models

from .user import Customer


class Address(models.Model):
    """Address: id, street, description, city, district - composition Customer 1 : 0..*"""
    street = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    city = models.CharField(max_length=100)
    district = models.CharField(max_length=100)
    customer = models.ForeignKey(
        Customer, on_delete=models.CASCADE, related_name='addresses', null=True, blank=True
    )


class PhoneNumber(models.Model):
    """PhoneNumber: phone, description - aggregation Customer 1 : 0..* PhoneNumber"""
    phone = models.CharField(max_length=20)
    description = models.CharField(max_length=255, blank=True)
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE, related_name='phone_numbers')


class CustomerStatistics(models.Model):
    """CustomerStatistics: stDate, endDate - Customer 1 : 0..* CustomerStatistics"""
    st_date = models.DateField()
    end_date = models.DateField()
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE, related_name='statistics')
