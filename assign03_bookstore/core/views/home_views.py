"""Home views - Home.html"""
from django.shortcuts import render
from django.contrib.auth.decorators import login_required

from core.dao import BookDAO
from core.models import Book


def home_view(request):
    """Home.html - Trang chủ"""
    book_dao = BookDAO()
    q = request.GET.get("q", "").strip()
    if q:
        books = book_dao.get_book_by_condition(title__icontains=q)[:12]
    else:
        books = book_dao.get_book_by_condition()[:12]
    return render(request, "home/home.html", {"books": books})
