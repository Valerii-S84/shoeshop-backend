from django.db import models

class Product(models.Model):
    GENDER_CHOICES=[('men','Men'),('women','Women'),('kids','Kids'),('unisex','Unisex')]
    title=models.CharField(max_length=255)
    brand=models.CharField(max_length=120, blank=True)
    category=models.CharField(max_length=120, blank=True)
    gender=models.CharField(max_length=10, choices=GENDER_CHOICES, default='unisex')
    description=models.TextField(blank=True)
    care=models.TextField(blank=True)
    status=models.CharField(max_length=20, default='active')
    def __str__(self): return self.title

class Variant(models.Model):
    product=models.ForeignKey(Product,on_delete=models.CASCADE,related_name='variants')
    color=models.CharField(max_length=80, blank=True)
    size_eu=models.CharField(max_length=10)
    sku=models.CharField(max_length=64, unique=True)
    price=models.DecimalField(max_digits=10, decimal_places=2)
    compare_at=models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    weight=models.DecimalField(max_digits=8, decimal_places=3, null=True, blank=True)
    qty_available=models.IntegerField(default=0)
    tg_file_id=models.CharField(max_length=255, blank=True)
    def __str__(self): return f"{self.product.title} / {self.size_eu} / {self.color}"

class Image(models.Model):
    product=models.ForeignKey(Product,on_delete=models.CASCADE,related_name='images')
    url=models.URLField()
    alt=models.CharField(max_length=255, blank=True)
    sort=models.IntegerField(default=0)
