"""Package: account - Role, Permission, AccountRole, Notification"""
from django.db import models

from .user import User


class Role(models.Model):
    """Role: id, roleName, description"""
    role_name = models.CharField(max_length=100)
    description = models.CharField(max_length=255, blank=True)


class Permission(models.Model):
    """Permission: id, permcode, module"""
    perm_code = models.CharField(max_length=50)
    module = models.CharField(max_length=100)
    roles = models.ManyToManyField(Role, related_name='permissions', blank=True)


class AccountRole(models.Model):
    """AccountRole: assignedDate, expire, status, note - links User to Role"""
    assigned_date = models.DateField()
    expire = models.DateField()
    status = models.BooleanField(default=True)
    note = models.TextField(blank=True)
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='account_roles')
    role = models.ForeignKey(Role, on_delete=models.CASCADE, related_name='account_roles', null=True, blank=True)


class Notification(models.Model):
    """Notification: id, title, content, isRead - aggregation Account 1 : 0..* Notification"""
    title = models.CharField(max_length=255)
    content = models.TextField()
    is_read = models.BooleanField(default=False)
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='notifications')
