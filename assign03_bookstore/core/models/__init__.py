"""
Models package - chia theo domain để dễ quản lý.

Cấu trúc:
  user      - User, Customer, Employee, Department, Position, Contract, Payroll, TimeSheet
  address   - Address, PhoneNumber, CustomerStatistics
  account   - Role, Permission, AccountRole, Notification
  book      - Book, Ebook, PhysicalBook, AudioBook, Language, Publisher, Author, ...
  warehouse - WareHouse, Shelf, StockItem
  cart      - Cart, CartItem
  order     - OrderStatus, Order, OrderDetail
  payment   - PaymentGateway, Payment, CashPayment, DigitalPayment
  voucher   - Voucher, VoucherDetail
  shipment  - ShippingMethod, Carrier, Shipment
  invoice   - Invoice
"""
from .user import (
    User,
    Department,
    Position,
    Customer,
    Employee,
    Contract,
    Payroll,
    TimeSheet,
)
from .address import Address, PhoneNumber, CustomerStatistics
from .account import Role, Permission, AccountRole, Notification
from .book import (
    Language,
    Publisher,
    Author,
    Series,
    Category,
    Tag,
    Book,
    Ebook,
    PhysicalBook,
    AudioBook,
    DetailAuthor,
    BookImage,
    Rating,
)
from .warehouse import WareHouse, Shelf, StockItem
from .cart import Cart, CartItem
from .order import OrderStatus, Order, OrderDetail
from .payment import PaymentGateway, Payment, CashPayment, DigitalPayment
from .voucher import Voucher, VoucherDetail
from .shipment import ShippingMethod, Carrier, Shipment
from .invoice import Invoice

__all__ = [
    "User", "Department", "Position", "Customer", "Employee",
    "Contract", "Payroll", "TimeSheet",
    "Address", "PhoneNumber", "CustomerStatistics",
    "Role", "Permission", "AccountRole", "Notification",
    "Language", "Publisher", "Author", "Series", "Category", "Tag",
    "Book", "Ebook", "PhysicalBook", "AudioBook",
    "DetailAuthor", "BookImage", "Rating",
    "WareHouse", "Shelf", "StockItem",
    "Cart", "CartItem",
    "OrderStatus", "Order", "OrderDetail",
    "PaymentGateway", "Payment", "CashPayment", "DigitalPayment",
    "Voucher", "VoucherDetail",
    "ShippingMethod", "Carrier", "Shipment",
    "Invoice",
]
