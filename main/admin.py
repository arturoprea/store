from django.contrib import admin
from .models import Category, Size, Products, \
    ProductImage, ProductSize
# Register your models here.

class ProductImageInline(admin.TabularInline):
    model = ProductImage
    extra = 1
    
class ProductSizeInline(admin.TabularInline):
    model = ProductSize
    extra = 1
    
class ProductsAdmin(admin.ModelAdmin):
    list_display = ['name', 'category', 'color', 'price']
    list_filter = ['category', 'color']
    search_fields = ['name', 'color', 'desc']
    prepopulated_fields = {'slug': ('name',)}
    inlines = [ProductImageInline, ProductSizeInline]
    
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'slug']
    prepopulated_fields = {'slug': ('name',)}
    
class SizeAdmin(admin.ModelAdmin):
    list_display = ['name']
    
admin.site.register(Category, CategoryAdmin)
admin.site.register(Size, SizeAdmin)
admin.site.register(Products, ProductsAdmin)
