"""Package: user - User, Customer, Employee, HR"""
from django.db import models
from django.contrib.auth.models import AbstractUser


class User(AbstractUser):
    """User: id, fullname, dateOfbirth, gender, email"""
    fullname = models.CharField(max_length=255, blank=True)
    date_of_birth = models.DateField(null=True, blank=True)
    gender = models.BooleanField(null=True, blank=True)


class Department(models.Model):
    """Department: id, name, budget"""
    name = models.CharField(max_length=100)
    budget = models.FloatField(default=0)

    def __str__(self):
        return self.name


class Position(models.Model):
    """Position: id, title, minsalary"""
    title = models.CharField(max_length=100)
    min_salary = models.FloatField(default=0)

    def __str__(self):
        return self.title


class Customer(User):
    """Customer kế thừa User: loyalpoint, membershiplevel, registration"""
    loyalty_point = models.IntegerField(default=0)
    membership_level = models.CharField(max_length=50, blank=True)
    registration = models.DateField(null=True, blank=True)


class Employee(User):
    """Employee kế thừa User: hireDate, baseSalary, socialSecurityNumber"""
    hire_date = models.DateField(null=True, blank=True)
    base_salary = models.FloatField(default=0)
    social_security_number = models.CharField(max_length=50, blank=True)
    department = models.ForeignKey(Department, on_delete=models.SET_NULL, null=True, blank=True)
    position = models.ForeignKey(Position, on_delete=models.SET_NULL, null=True, blank=True)


class Contract(models.Model):
    """Contract: id, stDate, enDate, type - composition Employee 1 : 0..*"""
    st_date = models.DateField()
    en_date = models.DateField()
    type = models.CharField(max_length=50)
    employee = models.ForeignKey(Employee, on_delete=models.CASCADE, related_name='contracts')


class Payroll(models.Model):
    """Payroll: id, totalincome, deduction, netpay - composition Contract 1 : 1"""
    total_income = models.FloatField(default=0)
    deduction = models.FloatField(default=0)
    net_pay = models.FloatField(default=0)
    contract = models.OneToOneField(Contract, on_delete=models.CASCADE, related_name='payroll')


class TimeSheet(models.Model):
    """TimeSheet: id, checkinTime, checkoutTime, hourswork - composition Employee 1 : 0..*"""
    checkin_time = models.DateTimeField()
    checkout_time = models.DateTimeField()
    hours_work = models.FloatField(default=0)
    employee = models.ForeignKey(Employee, on_delete=models.CASCADE, related_name='timesheets')
