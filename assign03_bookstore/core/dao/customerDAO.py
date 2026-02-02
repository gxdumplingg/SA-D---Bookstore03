"""CustomerDAO - xử lý đăng ký, đặt hàng, lịch sử đơn"""
from core.dao.base import DAO
from core.models import Customer, User, Order


class CustomerDAO(DAO):
    """DAO cho Customer: register, placeOrder, viewOrderHistory"""

    def __init__(self):
        super().__init__()

    def register(self, user: User) -> bool:
        """Đăng ký User mới (tạo Customer) - user cần set_password() trước khi gọi"""
        try:
            user.save()
            return True
        except Exception:
            return False

    def place_order(self, order: Order) -> bool:
        """Đặt hàng - lưu Order"""
        try:
            order.save()
            return True
        except Exception:
            return False

    def view_order_history(self, cus_id: str):
        """Xem lịch sử đơn hàng của customer"""
        return Order.objects.filter(customer_id=cus_id).order_by("-order_date")

    def get_customer_info(self, user_id):
        """Lấy thông tin Customer theo user id"""
        try:
            return Customer.objects.get(pk=user_id)
        except Customer.DoesNotExist:
            return None
