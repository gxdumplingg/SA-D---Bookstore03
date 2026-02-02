"""Auth views - Login, Register"""
from django.shortcuts import render, redirect
from django.contrib.auth import login as auth_login, logout as auth_logout
from django.contrib import messages

from core.dao import UserDAO, CustomerDAO
from core.models import Customer


def login_view(request):
    """Login.html"""
    if request.user.is_authenticated:
        return redirect("home")
    if request.method == "POST":
        username = request.POST.get("username", "").strip()
        password = request.POST.get("password", "")
        user_dao = UserDAO()
        if user_dao.login(username, password):
            user = user_dao.get_user_by_username(username)
            if user:
                auth_login(request, user)
                messages.success(request, "Đăng nhập thành công.")
                next_url = request.GET.get("next") or request.POST.get("next")
                return redirect(next_url if next_url else "home")
        messages.error(request, "Tên đăng nhập hoặc mật khẩu không đúng.")
    return render(request, "auth/login.html")


def register_view(request):
    """Register.html"""
    if request.user.is_authenticated:
        return redirect("home")
    if request.method == "POST":
        username = request.POST.get("username", "").strip()
        email = request.POST.get("email", "").strip()
        fullname = request.POST.get("fullname", "").strip()
        password1 = request.POST.get("password1", "")
        password2 = request.POST.get("password2", "")
        user_dao = UserDAO()
        customer_dao = CustomerDAO()
        if not user_dao.validate_email(email):
            messages.error(request, "Email không hợp lệ.")
        elif password1 != password2:
            messages.error(request, "Mật khẩu xác nhận không khớp.")
        elif len(password1) < 8:
            messages.error(request, "Mật khẩu phải có ít nhất 8 ký tự.")
        else:
            try:
                user = Customer(username=username, email=email, fullname=fullname)
                user.set_password(password1)
                if customer_dao.register(user):
                    messages.success(request, "Đăng ký thành công. Vui lòng đăng nhập.")
                    return redirect("login")
            except Exception:
                messages.error(request, "Tên đăng nhập hoặc email đã tồn tại.")
    return render(request, "auth/register.html")


def logout_view(request):
    """Đăng xuất"""
    auth_logout(request)
    messages.success(request, "Đã đăng xuất.")
    return redirect("home")
