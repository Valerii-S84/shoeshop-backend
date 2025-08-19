from rest_framework import serializers
from .models import Product, Variant, Image

class ImageSerializer(serializers.ModelSerializer):
    class Meta:
        model=Image
        fields=['url','alt','sort']

class VariantSerializer(serializers.ModelSerializer):
    class Meta:
        model=Variant
        fields=['id','color','size_eu','sku','price','compare_at','qty_available','tg_file_id']

class ProductSerializer(serializers.ModelSerializer):
    variants=VariantSerializer(many=True, read_only=True)
    images=ImageSerializer(many=True, read_only=True)
    class Meta:
        model=Product
        fields=['id','title','brand','category','gender','description','care','status','variants','images']
