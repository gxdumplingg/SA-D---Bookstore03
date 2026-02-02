"""AddressDAO - xử lý Address: getAddress"""
from core.dao.base import DAO
from core.models import Address


class AddressDAO(DAO):
    """DAO cho Address: getAddress"""

    def __init__(self):
        super().__init__()

    def get_address(self, id_cus: str | int):
        """Lấy địa chỉ của customer (có thể nhiều địa chỉ)"""
        return Address.objects.filter(customer_id=id_cus)
