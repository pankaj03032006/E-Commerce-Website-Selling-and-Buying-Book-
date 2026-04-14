from django.contrib import admin
from .models import Book  # Remove Order from this line

@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ['title', 'author', 'price', 'seller_name', 'category', 'created_at']
    list_filter = ['category', 'created_at']
    search_fields = ['title', 'author', 'seller_name']
    readonly_fields = ['created_at', 'updated_at']