import json, decimal
from django.views.decorators.csrf import csrf_exempt
from django.http import JsonResponse, HttpResponse
from django.conf import settings
from rest_framework.decorators import api_view
from catalog.models import Variant
from .models import Order, OrderItem
import stripe

stripe.api_key = settings.STRIPE_SECRET_KEY

def _to_cents(amount: decimal.Decimal):
    return int(decimal.Decimal(amount).quantize(decimal.Decimal('0.01')) * 100)

@api_view(['POST'])
def checkout_view(request):
    try:
        payload = request.data
        items = payload.get('items', [])
        if not items:
            return JsonResponse({'detail':'items required'}, status=400)

        currency = settings.STRIPE_CURRENCY
        order = Order.objects.create(
            tg_user_id=payload.get('tg_user_id'),
            phone=payload.get('phone',''),
            shipping_address=payload.get('shipping_address',''),
            currency=currency,
        )

        line_items = []
        total = decimal.Decimal('0.00')
        for it in items:
            variant = Variant.objects.select_related('product').get(id=it['variant_id'])
            qty = int(it.get('qty',1))
            if qty < 1: 
                continue
            OrderItem.objects.create(order=order, variant=variant, qty=qty, price=variant.price)
            total += variant.price * qty
            line_items.append({
                'quantity': qty,
                'price_data': {
                    'currency': currency,
                    'product_data': {'name': f"{variant.product.title} ({variant.size_eu})", 'description': f"SKU {variant.sku}"},
                    'unit_amount': _to_cents(variant.price)
                }
            })

        order.total = total
        order.save(update_fields=['total'])

        session = stripe.checkout.Session.create(
            mode='payment',
            line_items=line_items,
            success_url=(payload.get('success_url') or 'http://localhost:8000/success') + '?session_id={CHECKOUT_SESSION_ID}',
            cancel_url=payload.get('cancel_url') or 'http://localhost:8000/cancel',
            metadata={'order_id': str(order.id)},
        )
        order.stripe_session_id = session.id
        order.save(update_fields=['stripe_session_id'])

        return JsonResponse({'order_id': order.id, 'checkout_url': session.url})
    except Variant.DoesNotExist:
        return JsonResponse({'detail':'variant not found'}, status=404)
    except Exception as e:
        return JsonResponse({'detail': str(e)}, status=500)

@csrf_exempt
def stripe_webhook(request):
    payload = request.body
    sig = request.META.get('HTTP_STRIPE_SIGNATURE','')
    try:
        event = stripe.Webhook.construct_event(payload, sig, settings.STRIPE_WEBHOOK_SECRET)
    except Exception:
        return HttpResponse(status=400)

    if event['type'] == 'checkout.session.completed':
        session = event['data']['object']
        order_id = session.get('metadata', {}).get('order_id')
        if order_id:
            try:
                order = Order.objects.get(id=order_id)
                order.payment_status = 'paid'
                order.stripe_payment_intent = session.get('payment_intent') or ''
                order.save(update_fields=['payment_status','stripe_payment_intent'])
            except Order.DoesNotExist:
                pass
    return HttpResponse(status=200)
