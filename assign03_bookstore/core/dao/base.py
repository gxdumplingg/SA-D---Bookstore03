"""Base DAO class - tất cả DAO kế thừa từ đây"""
from django.db import connection


class DAO:
    """Base class cho các DAO - chứa database connection"""

    def __init__(self):
        self._con = connection
