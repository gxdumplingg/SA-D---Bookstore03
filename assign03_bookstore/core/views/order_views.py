"""Order views - Order.html, QrScreen.html"""
import base64
import urllib.parse
from io import BytesIO

from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages

from core.dao import OrderDAO
from core.models import Order, Customer


def _generate_qr_base64(data: str, size: int = 256) -> str | None:
    """Sinh QR code từ chuỗi, trả base64 PNG. Nếu không có qrcode thì dùng API ngoài (trả None = dùng img URL)."""
    try:
        import qrcode

        qr = qrcode.QRCode(version=1, box_size=10, border=4)
        qr.add_data(data)
        qr.make(fit=True)
        img = qr.make_image(fill_color="black", back_color="white")
        img = img.resize((size, size))
        buf = BytesIO()
        img.save(buf, format="PNG")
        return base64.b64encode(buf.getvalue()).decode()
    except ImportError:
        return None


@login_required
def orders_view(request):
    """Danh sách đơn hàng"""
    try:
        customer = Customer.objects.get(pk=request.user.pk)
    except Customer.DoesNotExist:
        return render(request, "orders/order_list.html", {"orders": []})
    orders = Order.objects.filter(customer=customer).order_by("-order_date")[:20]
    return render(request, "orders/order_list.html", {"orders": orders})


@login_required
def order_detail_view(request, order_id):
    """Order.html - Chi tiết 1 đơn hàng (màn xác nhận trước khi thanh toán QR)"""
    order = get_object_or_404(Order, pk=order_id, customer_id=request.user.pk)
    total = OrderDAO().calculate_total(order)
    return render(request, "orders/order.html", {"order": order, "total": total})


@login_required
def order_qr_view(request, order_id):
    """QrScreen.html - Màn hình QR thanh toán"""
    order = get_object_or_404(Order, pk=order_id, customer_id=request.user.pk)
    total = OrderDAO().calculate_total(order)

    # Chỉ cho phép thanh toán QR khi đơn còn PENDING
    if order.status.upper() == "PAID":
        messages.info(request, "Đơn hàng này đã thanh toán.")
        return redirect("order_detail", order_id=order_id)

    # Sinh QR code chứa: BOOKSTORE|order_id|amount
    qr_data_str = f"BOOKSTORE|ORDER_{order.id}|{int(total)}"
    qr_b64 = _generate_qr_base64(qr_data_str)
    # Fallback: dùng API ngoài nếu chưa cài qrcode
    qr_img_url = None
    if not qr_b64:
        qr_img_url = f"https://api.qrserver.com/v1/create-qr-code/?size=256x256&data={urllib.parse.quote(qr_data_str)}"

    return render(
        request,
        "orders/qr_screen.html",
        {"order": order, "total": total, "qr_b64": qr_b64, "qr_img_url": qr_img_url},
    )


@login_required
def order_qr_confirm_view(request, order_id):
    """Giả lập quét QR thành công -> đánh dấu đơn đã thanh toán"""
    order = get_object_or_404(Order, pk=order_id, customer_id=request.user.pk)
    if order.status.upper() != "PAID":
        order.status = "PAID"
        order.save()
    messages.success(request, "Đặt hàng thành công! Thanh toán đã hoàn tất.")
    return redirect("order_detail", order_id=order_id)
