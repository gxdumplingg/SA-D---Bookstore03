"""BookDAO - xử lý Book: getBookbycondition, getBookDetail"""
from core.dao.base import DAO
from core.models import Book


class BookDAO(DAO):
    """DAO cho Book: getBookbycondition, getBookDetail"""

    def __init__(self):
        super().__init__()

    def get_book_by_condition(self, **kwargs):
        """Lấy danh sách Book theo điều kiện (filter) - bao gồm cả PhysicalBook, Ebook, AudioBook"""
        return list(
            Book.objects.select_related("language", "publisher", "series")
            .prefetch_related("images")
            .filter(**kwargs)
            .order_by("-id")
        )

    def get_book_detail(self, book_id: str | int):
        """Lấy chi tiết Book theo id"""
        try:
            return Book.objects.get(pk=book_id)
        except Book.DoesNotExist:
            return None
