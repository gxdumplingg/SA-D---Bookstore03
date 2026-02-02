"""Profile views - Cập nhật thông tin, theo dõi đơn, lịch sử mua hàng"""
from datetime import timedelta

from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages

from core.dao import OrderDAO
from core.models import Order, Customer


def _get_customer(user):
    """Lấy Customer nếu có, None nếu User thường"""
    try:
        return Customer.objects.get(pk=user.pk)
    except Customer.DoesNotExist:
        return None


def _fake_tracking_events(order):
    """Giả lập các bước theo dõi đơn hàng dựa trên order_date và status"""
    base = order.order_date
    steps = [
        (base, "Đã tiếp nhận đơn hàng", "Trung tâm xử lý BookStore"),
        (base + timedelta(hours=2), "Đang đóng gói", "Kho BookStore"),
    ]
    if order.status.upper() == "PAID":
        steps.extend([
            (base + timedelta(days=1), "Đã giao cho đơn vị vận chuyển", "Bưu điện / Giao hàng nhanh"),
            (base + timedelta(days=2), "Đang trên đường giao", "Trên đường đến bạn"),
            (base + timedelta(days=3), "Đã giao hàng", "Đã nhận hàng"),
        ])
    else:
        steps.append((base + timedelta(hours=4), "Chờ thanh toán", "Vui lòng thanh toán để tiếp tục giao hàng"))
    return steps


@login_required
def profile_view(request):
    """Trang Profile - thông tin, đơn hàng, lịch sử"""
    customer = _get_customer(request.user)
    orders = []
    if customer:
        orders = Order.objects.filter(customer=customer).select_related().order_by("-order_date")[:30]

    return render(
        request,
        "profile/profile.html",
        {"profile_user": request.user, "customer": customer, "orders": orders},
    )


@login_required
def profile_edit_view(request):
    """Cập nhật thông tin người dùng"""
    user = request.user
    if request.method == "POST":
        fullname = request.POST.get("fullname", "").strip()
        email = request.POST.get("email", "").strip()
        date_str = request.POST.get("date_of_birth", "").strip()
        gender_val = request.POST.get("gender", "")

        if not fullname:
            messages.error(request, "Họ tên không được để trống.")
        elif not email:
            messages.error(request, "Email không được để trống.")
        else:
            user.fullname = fullname
            user.email = email
            if date_str:
                try:
                    from datetime import datetime

                    user.date_of_birth = datetime.strptime(date_str, "%Y-%m-%d").date()
                except ValueError:
                    pass
            if gender_val == "1":
                user.gender = True
            elif gender_val == "0":
                user.gender = False
            else:
                user.gender = None
            user.save()
            messages.success(request, "Đã cập nhật thông tin.")
            return redirect("profile")

    return render(request, "profile/profile_edit.html", {"profile_user": user})


@login_required
def order_tracking_view(request, order_id):
    """Giả lập theo dõi đơn hàng - hiển thị các bước vận chuyển"""
    order = get_object_or_404(Order, pk=order_id, customer_id=request.user.pk)
    total = OrderDAO().calculate_total(order)
    tracking_number = f"BKST{order.id:06d}{order.order_date.strftime('%Y%m%d')}"
    events = _fake_tracking_events(order)

    return render(
        request,
        "profile/order_tracking.html",
        {"order": order, "total": total, "tracking_number": tracking_number, "events": events},
    )
