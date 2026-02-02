"""CartDAO - xử lý Cart: additem, removeItem, changequantity, clear, getCart"""
from core.dao.base import DAO
from core.models import Cart, CartItem, Customer, Book


class CartDAO(DAO):
    """DAO cho Cart: additem, removeItem, changequantity, clear, getCart"""

    def __init__(self):
        super().__init__()

    def add_item(self, item: CartItem, cart_id: str | int) -> bool:
        """Thêm item vào giỏ hàng"""
        try:
            item.cart_id = cart_id
            item.save()
            return True
        except Exception:
            return False

    def remove_item(self, item: CartItem) -> bool:
        """Xóa item khỏi giỏ hàng"""
        try:
            item.delete()
            return True
        except Exception:
            return False

    def change_quantity(self, item: CartItem, tang: bool) -> bool:
        """Thay đổi số lượng: tang=True tăng, tang=False giảm. Về 0 thì xóa khỏi giỏ."""
        try:
            if tang:
                item.quantity += 1
                item.save()
            else:
                if item.quantity <= 1:
                    item.delete()
                else:
                    item.quantity -= 1
                    item.save()
            return True
        except Exception:
            return False

    def clear(self, cart: Cart) -> bool:
        """Xóa toàn bộ item trong giỏ"""
        try:
            cart.items.all().delete()
            cart.total_items = 0
            cart.save()
            return True
        except Exception:
            return False

    def get_cart(self, cus_id: str | int) -> Cart | None:
        """Lấy Cart của customer"""
        try:
            return Cart.objects.get(customer_id=cus_id)
        except Cart.DoesNotExist:
            return None
