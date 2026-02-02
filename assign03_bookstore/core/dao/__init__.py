"""
DAO package - Data Access Object theo UML.

Cấu trúc:
  base       - DAO (base class)
  userDAO    - UserDAO: validateEmail, Login
  customerDAO - CustomerDAO: register, placeOrder, viewOrderHistory
  bookDAO    - BookDAO: getBookbycondition, getBookDetail
  cartDAO    - CartDAO: additem, removeItem, changequantity, clear, getCart
  addressDAO - AddressDAO: getAddress
  orderDAO   - OrderDAO: calculateTotal, updateStatus, createOrder
"""
from .base import DAO
from .userDAO import UserDAO
from .customerDAO import CustomerDAO
from .bookDAO import BookDAO
from .cartDAO import CartDAO
from .addressDAO import AddressDAO
from .orderDAO import OrderDAO

__all__ = [
    "DAO",
    "UserDAO",
    "CustomerDAO",
    "BookDAO",
    "CartDAO",
    "AddressDAO",
    "OrderDAO",
]
