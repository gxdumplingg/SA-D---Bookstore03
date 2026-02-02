"""Cart views - Cart.html, CheckOut.html"""
from decimal import Decimal
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse

from core.dao import CartDAO, BookDAO, OrderDAO
from core.models import Cart, CartItem, Customer, Order, OrderDetail


def _get_or_create_cart(user):
    """Lấy hoặc tạo cart cho user (bất kỳ User nào đều có giỏ)"""
    cart, _ = Cart.objects.get_or_create(user=user)
    return cart


@login_required
def cart_view(request):
    """Cart.html"""
    cart = _get_or_create_cart(request.user)
    add_id = request.GET.get("add")
    remove_id = request.GET.get("remove")
    qty_up = request.GET.get("qty_up")
    qty_down = request.GET.get("qty_down")
    cart_dao = CartDAO()
    if qty_up:
        try:
            item = CartItem.objects.get(pk=qty_up, cart=cart)
            cart_dao.change_quantity(item, True)
        except CartItem.DoesNotExist:
            pass
        return redirect("cart")
    if qty_down:
        try:
            item = CartItem.objects.get(pk=qty_down, cart=cart)
            cart_dao.change_quantity(item, False)
        except CartItem.DoesNotExist:
            pass
        return redirect("cart")
    if add_id:
        book = BookDAO().get_book_detail(add_id)
        if book:
            item, created = CartItem.objects.get_or_create(
                cart=cart, book=book, defaults={"quantity": 1}
            )
            if not created:
                cart_dao.change_quantity(item, True)
        return redirect("cart")
    if remove_id:
        try:
            item = CartItem.objects.get(pk=remove_id, cart=cart)
            cart_dao.remove_item(item)
        except CartItem.DoesNotExist:
            pass
        return redirect("cart")
    items = cart.items.select_related("book").all()
    total = sum(item.quantity * item.book.price for item in items)
    return render(request, "cart/cart.html", {"cart_items": items, "total": total})


@login_required
def checkout_view(request):
    """CheckOut.html"""
    cart = _get_or_create_cart(request.user)
    items = cart.items.select_related("book").all()
    if not items:
        return render(request, "cart/checkout.html", {"cart_items": [], "total": 0})
    total = sum(item.quantity * item.book.price for item in items)
    if request.method == "POST":
        try:
            customer = Customer.objects.get(pk=request.user.pk)
        except Customer.DoesNotExist:
            from django.contrib import messages
            messages.error(request, "Cần tài khoản Khách hàng để đặt hàng. Vui lòng đăng ký.")
            return render(request, "cart/checkout.html", {"cart_items": items, "total": total})
        try:
            order = Order(customer=customer, status="PENDING", note=request.POST.get("note", ""))
            OrderDAO().create_order(order)
            for item in items:
                OrderDetail.objects.create(
                    order=order, book=item.book, quantity=item.quantity, unit_price=item.book.price, discount=0
                )
            cart.items.all().delete()
            cart.total_items = 0
            cart.save()
            return redirect("order_detail", order_id=order.id)
        except Exception:
            pass
    return render(request, "cart/checkout.html", {"cart_items": items, "total": total})


def cart_add_ajax_view(request):
    """API thêm sách vào giỏ, trả JSON (dùng cho nút Thêm vào giỏ không redirect)"""
    if not request.user.is_authenticated:
        return JsonResponse({"success": False, "message": "Cần đăng nhập để thêm vào giỏ."})
    add_id = request.GET.get("add")
    if not add_id:
        return JsonResponse({"success": False, "message": "Thiếu id sách."})
    cart = _get_or_create_cart(request.user)
    book = BookDAO().get_book_detail(add_id)
    if not book:
        return JsonResponse({"success": False, "message": "Sách không tồn tại."})
    cart_dao = CartDAO()
    item, created = CartItem.objects.get_or_create(
        cart=cart, book=book, defaults={"quantity": 1}
    )
    if not created:
        cart_dao.change_quantity(item, True)
    return JsonResponse({"success": True})
