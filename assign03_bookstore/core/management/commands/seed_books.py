"""Lệnh tạo dữ liệu mẫu sách: python manage.py seed_books"""
from datetime import date
from django.core.management.base import BaseCommand
from core.models import (
    Language,
    Publisher,
    Category,
    Tag,
    PhysicalBook,
    BookImage,
)


# Thêm "image_url": "https://example.com/bia-sach.jpg" vào sách để dùng ảnh thật. Bỏ qua = ảnh random.
# Ví dụ: "image_url": "https://salt.tikicdn.com/cache/200x200/ts/product/..."
BOOKS_DATA = [
    {
        "title": "Đắc Nhân Tâm",
        "price": 79000,
        "description": "Cuốn sách kinh điển về nghệ thuật ứng xử và giao tiếp. Bán chạy nhất mọi thời đại.",
        "publish_date": date(2016, 1, 1),
        "dimension": "14.5 x 20.5 cm",
        "cover_type": "Bìa mềm",
        "page_count": 320,
        "stock_quantity": 100,
    },
    {
        "title": "Nhà Giả Kim",
        "price": 65000,
        "description": "Câu chuyện phiêu lưu tìm kiếm kho báu và ý nghĩa cuộc đời của chàng chăn cừu Santiago.",
        "publish_date": date(2018, 3, 15),
        "dimension": "13 x 20.5 cm",
        "cover_type": "Bìa mềm",
        "page_count": 208,
        "stock_quantity": 85,
    },
    {
        "title": "Tuổi Trẻ Đáng Giá Bao Nhiêu",
        "price": 89000,
        "description": "Hành trang cho tuổi trẻ - học cách sống có mục đích và theo đuổi đam mê.",
        "publish_date": date(2018, 9, 1),
        "dimension": "14 x 20.5 cm",
        "cover_type": "Bìa mềm",
        "page_count": 280,
        "stock_quantity": 120,
    },
    {
        "title": "Sapiens - Lược Sử Loài Người",
        "price": 199000,
        "description": "Cuốn sách khoa học bestseller về lịch sử loài người từ thời đồ đá đến hiện đại.",
        "publish_date": date(2020, 1, 10),
        "dimension": "16 x 24 cm",
        "cover_type": "Bìa cứng",
        "page_count": 552,
        "stock_quantity": 60,
    },
    {
        "title": "Cà Phê Cùng Tony",
        "price": 55000,
        "description": "Những câu chuyện truyền cảm hứng từ Tony Buổi Sáng về cách sống và làm việc.",
        "publish_date": date(2015, 6, 1),
        "dimension": "13 x 19 cm",
        "cover_type": "Bìa mềm",
        "page_count": 200,
        "stock_quantity": 150,
    },
    {
        "title": "Atomic Habits",
        "price": 129000,
        "description": "Thay đổi nhỏ, kết quả lớn - xây dựng thói quen tốt và bỏ thói quen xấu.",
        "publish_date": date(2019, 10, 15),
        "dimension": "14 x 21 cm",
        "cover_type": "Bìa mềm",
        "page_count": 320,
        "stock_quantity": 90,
    },
    {
        "title": "Flow - Dòng Chảy",
        "price": 159000,
        "description": "Dành cho những ai muốn tối ưu khả năng tập trung và trải nghiệm hạnh phúc trong công việc.",
        "publish_date": date(2021, 3, 7),
        "dimension": "14.5 x 20.5 cm",
        "cover_type": "Bìa mềm",
        "page_count": 400,
        "stock_quantity": 75,
    },
    {
        "title": "Không Gia Đình",
        "price": 69000,
        "description": "Hành trình phiêu lưu của cậu bé Remi không cha mẹ qua nước Pháp thế kỷ 19.",
        "publish_date": date(2017, 5, 20),
        "dimension": "14 x 20.5 cm",
        "cover_type": "Bìa mềm",
        "page_count": 448,
        "stock_quantity": 95,
    },
    {
        "title": "Deep Work",
        "price": 139000,
        "description": "Quy tắc để thành công trong nền kinh tế mới - làm việc sâu, tập trung cao độ.",
        "publish_date": date(2018, 11, 1),
        "dimension": "14 x 21 cm",
        "cover_type": "Bìa mềm",
        "page_count": 296,
        "stock_quantity": 70,
    },
    {
        "title": "Người Đua Diều",
        "price": 99000,
        "description": "Câu chuyện cảm động về tình bạn, tình cha con và sự chuộc lỗi tại Afghanistan.",
        "publish_date": date(2019, 2, 14),
        "dimension": "14 x 20.5 cm",
        "cover_type": "Bìa mềm",
        "page_count": 392,
        "stock_quantity": 80,
    },
]


class Command(BaseCommand):
    help = "Tạo dữ liệu mẫu: Language, Publisher, Category, Tag và sách"

    def handle(self, *args, **options):
        self.stdout.write("Đang tạo dữ liệu mẫu...")

        # Language
        lang_vi, _ = Language.objects.get_or_create(
            language_code="vi", defaults={"name": "Tiếng Việt", "is_default": True}
        )
        lang_en, _ = Language.objects.get_or_create(
            language_code="en", defaults={"name": "English", "is_default": False}
        )

        # Publisher
        publisher, _ = Publisher.objects.get_or_create(
            name="Nhà Xuất Bản Trẻ",
            defaults={"address": "161B Lý Chính Thắng, Q.3, TP.HCM", "email": "nxbtre@nxbtre.com.vn"},
        )
        publisher2, _ = Publisher.objects.get_or_create(
            name="First News - Trí Việt",
            defaults={"address": "11H Nguyễn Thị Minh Khai, Q.1, TP.HCM", "email": "firstnews@triviet.com"},
        )

        # Category
        cat_tamly, _ = Category.objects.get_or_create(name="Tâm lý - Kỹ năng", defaults={"des": "Sách phát triển bản thân"})
        cat_vanhoc, _ = Category.objects.get_or_create(name="Văn học", defaults={"des": "Tiểu thuyết, truyện"})
        cat_khoahoc, _ = Category.objects.get_or_create(name="Khoa học", defaults={"des": "Sách khoa học"})

        # Tags
        tags_data = ["Bestseller", "Khuyến đọc", "Self-help", "Kinh doanh", "Văn học"]
        tags = []
        for t in tags_data:
            tag, _ = Tag.objects.get_or_create(name=t)
            tags.append(tag)

        # Books
        created = 0
        for i, data in enumerate(BOOKS_DATA):
            book, was_created = PhysicalBook.objects.get_or_create(
                title=data["title"],
                defaults={
                    "price": data["price"],
                    "description": data["description"],
                    "publish_date": data["publish_date"],
                    "dimension": data["dimension"],
                    "language": lang_vi if i % 2 == 0 else lang_en,
                    "publisher": publisher if i % 2 == 0 else publisher2,
                    "weight": 300 + (i * 20),
                    "cover_type": data["cover_type"],
                    "page_count": data["page_count"],
                    "stock_quantity": data["stock_quantity"],
                },
            )
            if was_created:
                book.categories.add(cat_tamly if i % 3 == 0 else cat_vanhoc if i % 3 == 1 else cat_khoahoc)
                book.tags.add(tags[i % len(tags)])
                created += 1

        # Thêm ảnh cho sách: dùng image_url trong BOOKS_DATA nếu có (tìm theo title), không thì placeholder
        books_by_title = {b["title"]: b for b in BOOKS_DATA}
        for book in PhysicalBook.objects.all():
            if not book.images.exists():
                image_url = books_by_title.get(book.title, {}).get("image_url")
                if not image_url:
                    image_url = f"https://picsum.photos/seed/book{book.id}/200/300"
                BookImage.objects.get_or_create(
                    book=book,
                    defaults={
                        "url": image_url,
                        "is_primary": True,
                        "resolution": "200x300",
                    },
                )

        self.stdout.write(self.style.SUCCESS(f"Hoàn thành! Đã tạo {created} sách mới. Tổng: {PhysicalBook.objects.count()} sách (đã thêm ảnh)."))
