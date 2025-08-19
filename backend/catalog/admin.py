from django.contrib import admin
from .models import Product, Variant, Image

class ImageInline(admin.TabularInline):
    model=Image
    extra=1

class VariantInline(admin.TabularInline):
    model=Variant
    extra=1

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display=('id','title','brand','category','gender','status')
    search_fields=('title','brand','category')
    list_filter=('brand','gender','status')
    inlines=[VariantInline, ImageInline]

@admin.register(Variant)
class VariantAdmin(admin.ModelAdmin):
    list_display=('id','product','size_eu','sku','price','qty_available')
    search_fields=('sku','product__title')
    list_filter=('product__brand','size_eu')

@admin.register(Image)
class ImageAdmin(admin.ModelAdmin):
    list_display=('id','product','url','sort')
