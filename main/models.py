from django.db import models
from django.utils.text import slugify

# ---------------------- CATEGORY MODEL ----------------------
# Represents a product category
class Category(models.Model):
    name = models.CharField(max_length=20)
    slug = models.CharField(max_length=25, unique=True)

    
    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)
    
    
    def __str__(self):
        return self.name


# ---------------------- SIZE MODEL ----------------------
# Represents a size option for products.
class Size(models.Model):
    name = models.CharField(max_length=20)
    
    
    def __str__(self):
        return self.name


# ---------------------- PRODUCTSIZE MODEL ----------------------
# Represents the relationship between a product and a size,
# and stores how many items of that size are in stock.
class ProductSize(models.Model):
    product = models.ForeignKey('Products', on_delete=models.CASCADE,
                                related_name='product_size')
    size = models.ForeignKey(Size, on_delete=models.CASCADE)
    stock = models.PositiveBigIntegerField(default=0)
    
    def __str__(self):
        return f"{self.size.name} ({self.stock} in stock) for {self.product.name}"


# ---------------------- PRODUCTS MODEL ----------------------
# Represents the main product in the store (e.g., Polo Shirt, Leather Jacket, etc.)
class Products(models.Model):
    name = models.CharField(max_length=100)
    slug = models.CharField(max_length=100, unique=True)
    category = models.ForeignKey(Category, on_delete=models.CASCADE, 
                                 related_name='products')
    
    color = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    desc = models.TextField(blank=True)
    main_image = models.ImageField(upload_to='products/main/')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)
        
    def __str__(self):
        return self.name


# ---------------------- PRODUCTIMAGE MODEL ----------------------
# Represents additional (secondary) images of a product.
class ProductImage(models.Model):
    product = models.ForeignKey(Products, on_delete=models.CASCADE,
                                related_name='images')
    image = models.ImageField(upload_to='products/images/')