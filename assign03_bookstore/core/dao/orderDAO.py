"""OrderDAO - xử lý Order: calculateTotal, updateStatus, createOrder"""
from decimal import Decimal
from core.dao.base import DAO
from core.models import Order, OrderDetail


class OrderDAO(DAO):
    """DAO cho Order: calculateTotal, updateStatus, createOrder"""

    def __init__(self):
        super().__init__()

    def calculate_total(self, order: Order) -> float:
        """Tính tổng tiền đơn hàng từ OrderDetail"""
        total = Decimal("0")
        for detail in order.details.all():
            item_total = detail.quantity * detail.unit_price * (1 - detail.discount / 100)
            total += Decimal(str(item_total))
        return float(total)

    def update_status(self, order: Order, status: str = None) -> bool:
        """Cập nhật trạng thái đơn hàng"""
        try:
            if status:
                order.status = status
            order.save()
            return True
        except Exception:
            return False

    def create_order(self, order: Order) -> bool:
        """Tạo đơn hàng mới"""
        try:
            order.save()
            return True
        except Exception:
            return False
