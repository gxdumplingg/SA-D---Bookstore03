from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin

from .models import (
    User,
    Customer,
    Employee,
    Department,
    Position,
    Address,
    PhoneNumber,
    Category,
    Tag,
    Language,
    Publisher,
    Author,
    Series,
    Book,
    Ebook,
    PhysicalBook,
    AudioBook,
    BookImage,
    Rating,
    Order,
    OrderDetail,
    OrderStatus,
    Cart,
    CartItem,
    Voucher,
)


# ============ USER ============
@admin.register(User)
class UserAdmin(BaseUserAdmin):
    list_display = ["username", "email", "fullname", "is_staff", "is_active"]
    list_filter = ["is_staff", "is_active"]
    search_fields = ["username", "email", "fullname"]
    ordering = ["username"]
    fieldsets = BaseUserAdmin.fieldsets + (
        (None, {"fields": ("fullname", "date_of_birth", "gender")}),
    )


@admin.register(Customer)
class CustomerAdmin(admin.ModelAdmin):
    list_display = ["username", "email", "loyalty_point", "membership_level", "registration"]
    list_filter = ["membership_level"]
    search_fields = ["username", "email", "fullname"]


@admin.register(Employee)
class EmployeeAdmin(admin.ModelAdmin):
    list_display = ["username", "email", "department", "position", "hire_date", "base_salary"]
    list_filter = ["department", "position"]


admin.site.register(Department)
admin.site.register(Position)
admin.site.register(Address)
admin.site.register(PhoneNumber)


# ============ BOOK ============
class BookImageInline(admin.TabularInline):
    model = BookImage
    extra = 1


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ["name", "des"]
    search_fields = ["name"]


@admin.register(Tag)
class TagAdmin(admin.ModelAdmin):
    list_display = ["name"]
    search_fields = ["name"]


admin.site.register(Language)
admin.site.register(Publisher)
admin.site.register(Author)
admin.site.register(Series)


@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ["title", "price", "publish_date", "language", "publisher"]
    list_filter = ["language", "publisher"]
    search_fields = ["title", "description"]
    filter_horizontal = ["categories", "tags"]
    inlines = [BookImageInline]
    date_hierarchy = "publish_date"


@admin.register(PhysicalBook)
class PhysicalBookAdmin(admin.ModelAdmin):
    list_display = ["title", "price", "stock_quantity", "cover_type", "page_count"]
    list_filter = ["cover_type"]
    search_fields = ["title"]


@admin.register(Ebook)
class EbookAdmin(admin.ModelAdmin):
    list_display = ["title", "price", "file_format", "file_size"]
    list_filter = ["file_format"]
    search_fields = ["title"]


@admin.register(AudioBook)
class AudioBookAdmin(admin.ModelAdmin):
    list_display = ["title", "price", "duration", "narrator"]
    search_fields = ["title", "narrator"]


@admin.register(BookImage)
class BookImageAdmin(admin.ModelAdmin):
    list_display = ["book", "url", "is_primary"]


@admin.register(Rating)
class RatingAdmin(admin.ModelAdmin):
    list_display = ["book", "rating", "status", "comment"]


# ============ ORDER ============
class OrderDetailInline(admin.TabularInline):
    model = OrderDetail
    extra = 0


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ["id", "customer", "order_date", "status"]
    list_filter = ["status"]
    date_hierarchy = "order_date"
    inlines = [OrderDetailInline]


admin.site.register(OrderStatus)
admin.site.register(OrderDetail)


# ============ CART ============
@admin.register(Cart)
class CartAdmin(admin.ModelAdmin):
    list_display = ["id", "user", "total_items", "last_update"]


@admin.register(CartItem)
class CartItemAdmin(admin.ModelAdmin):
    list_display = ["cart", "book", "quantity", "is_selected"]


# ============ VOUCHER ============
@admin.register(Voucher)
class VoucherAdmin(admin.ModelAdmin):
    list_display = ["id", "st_date", "end_date", "discount_type", "percent_discount"]
