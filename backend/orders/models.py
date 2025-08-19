from django.db import models
from catalog.models import Variant

class Order(models.Model):
    PAYMENT_STATUS=[('pending','Pending'),('paid','Paid'),('failed','Failed'),('refunded','Refunded')]
    created_at=models.DateTimeField(auto_now_add=True)
    tg_user_id=models.BigIntegerField(null=True, blank=True)
    phone=models.CharField(max_length=40, blank=True)
    shipping_address=models.TextField(blank=True)
    total=models.DecimalField(max_digits=10, decimal_places=2, default=0)
    currency=models.CharField(max_length=8, default='EUR')
    payment_status=models.CharField(max_length=12, choices=PAYMENT_STATUS, default='pending')
    stripe_session_id=models.CharField(max_length=255, blank=True)
    stripe_payment_intent=models.CharField(max_length=255, blank=True)

class OrderItem(models.Model):
    order=models.ForeignKey(Order,on_delete=models.CASCADE,related_name='items')
    variant=models.ForeignKey(Variant,on_delete=models.PROTECT)
    qty=models.IntegerField(default=1)
    price=models.DecimalField(max_digits=10, decimal_places=2)
