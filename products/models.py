from django.db import models


class Product(models.Model):
    CATEGORY_CHOICES = [
        ('skincare', 'สกินแคร์'),
        ('makeup', 'เมคอัพ'),
        ('perfume', 'น้ำหอม'),
        ('bodycare', 'บอดี้แคร์'),
        ('haircare', 'แฮร์แคร์'),
    ]

    name = models.CharField(max_length=200, verbose_name='ชื่อสินค้า')
    brand = models.CharField(max_length=100, verbose_name='แบรนด์')
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES, verbose_name='หมวดหมู่')
    description = models.TextField(blank=True, verbose_name='รายละเอียด')
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name='ราคา (บาท)')
    stock = models.PositiveIntegerField(default=0, verbose_name='สต็อก')
    image = models.ImageField(upload_to='products/', blank=True, null=True, verbose_name='รูปสินค้า')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.name} - {self.brand}"
