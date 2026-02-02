"""Package: book - Book, Ebook, PhysicalBook, AudioBook và các entity liên quan"""
from django.db import models


class Language(models.Model):
    """Language: languageCode, name, isDefault"""
    language_code = models.CharField(max_length=10, unique=True)
    name = models.CharField(max_length=100)
    is_default = models.BooleanField(default=False)

    def __str__(self):
        return self.name


class Publisher(models.Model):
    """Publisher: id, name, address, email"""
    name = models.CharField(max_length=255)
    address = models.CharField(max_length=255, blank=True)
    email = models.EmailField(blank=True)

    def __str__(self):
        return self.name


class Author(models.Model):
    """Author: id, fullName, biography, nationality"""
    full_name = models.CharField(max_length=255)
    biography = models.TextField(blank=True)
    nationality = models.CharField(max_length=100, blank=True)

    def __str__(self):
        return self.full_name


class Series(models.Model):
    """Series: id, name, totalVolume"""
    name = models.CharField(max_length=255)
    total_volume = models.IntegerField(default=1)

    def __str__(self):
        return self.name


class Category(models.Model):
    """Category: id, name, des"""
    name = models.CharField(max_length=100)
    des = models.TextField(blank=True)

    def __str__(self):
        return self.name


class Tag(models.Model):
    """Tag: tên tag cho sách"""
    name = models.CharField(max_length=50, unique=True)

    def __str__(self):
        return self.name


class Book(models.Model):
    """Book: id, title, description, publishDate, dimension - base class"""
    title = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    publish_date = models.DateField(null=True, blank=True)
    dimension = models.CharField(max_length=100, blank=True)
    price = models.FloatField(default=0)
    language = models.ForeignKey(Language, on_delete=models.SET_NULL, null=True, blank=True)
    publisher = models.ForeignKey(Publisher, on_delete=models.SET_NULL, null=True, blank=True)
    series = models.ForeignKey(Series, on_delete=models.SET_NULL, null=True, blank=True)
    categories = models.ManyToManyField(Category, related_name='books', blank=True)
    tags = models.ManyToManyField('Tag', related_name='books', blank=True)

    def __str__(self):
        return self.title


class Ebook(Book):
    """Ebook extends Book: filesize, fileFormat, downloadlink"""
    file_size = models.FloatField(default=0)
    file_format = models.CharField(max_length=20, blank=True)
    download_link = models.URLField(blank=True)


class PhysicalBook(Book):
    """PhysicalBook extends Book: weight, coverType, pageCount, stockQuantity"""
    weight = models.FloatField(default=0)
    cover_type = models.CharField(max_length=50, blank=True)
    page_count = models.IntegerField(default=0)
    stock_quantity = models.IntegerField(default=0)


class AudioBook(Book):
    """AudioBook extends Book: duration, narrator, sampleAudio, bitRate"""
    duration = models.FloatField(default=0)
    narrator = models.CharField(max_length=255, blank=True)
    sample_audio = models.URLField(blank=True)
    bit_rate = models.IntegerField(default=0)


class DetailAuthor(models.Model):
    """DetailAuthor: id, description - M2M Book <-> Author"""
    description = models.TextField(blank=True)
    book = models.ForeignKey(Book, on_delete=models.CASCADE, related_name='detail_authors')
    author = models.ForeignKey(Author, on_delete=models.CASCADE, related_name='detail_authors')


class BookImage(models.Model):
    """BookImage: id, url, isPrimary, resolution - composition Book 1..* : 1"""
    url = models.URLField()
    is_primary = models.BooleanField(default=False)
    resolution = models.CharField(max_length=50, blank=True)
    book = models.ForeignKey(Book, on_delete=models.CASCADE, related_name='images')


class Rating(models.Model):
    """Rating: id, rating, comment, status - Book 0..* : 1"""
    rating = models.IntegerField(default=0)
    comment = models.TextField(blank=True)
    status = models.CharField(max_length=50, default='PENDING')
    book = models.ForeignKey(Book, on_delete=models.CASCADE, related_name='ratings')
