from django.contrib import admin
from .models import Product


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ['name', 'brand', 'category', 'price', 'stock']
    list_filter = ['category', 'brand']
    search_fields = ['name', 'brand']
