"""UserDAO - xử lý User, login, validate email"""
import re
from core.dao.base import DAO
from core.models import User


class UserDAO(DAO):
    """DAO cho User: validateEmail, Login"""

    def __init__(self):
        super().__init__()

    def validate_email(self, email: str) -> bool:
        """Kiểm tra định dạng email hợp lệ"""
        if not email or not isinstance(email, str):
            return False
        pattern = r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"
        return bool(re.match(pattern, email.strip()))

    def login(self, username: str, password: str) -> bool:
        """Đăng nhập - trả về True nếu thành công"""
        try:
            user = User.objects.get(username=username)
            return user.check_password(password)
        except User.DoesNotExist:
            return False

    def get_user_by_username(self, username: str):
        """Lấy User theo username"""
        try:
            return User.objects.get(username=username)
        except User.DoesNotExist:
            return None
