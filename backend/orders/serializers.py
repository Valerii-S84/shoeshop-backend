from rest_framework import serializers
from .models import Order, OrderItem

class OrderItemSerializer(serializers.ModelSerializer):
    class Meta:
        model=OrderItem
        fields=['variant','qty','price']

class OrderSerializer(serializers.ModelSerializer):
    items=OrderItemSerializer(many=True, read_only=True)
    class Meta:
        model=Order
        fields=['id','created_at','tg_user_id','phone','shipping_address','total','currency','payment_status','items']
