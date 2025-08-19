from django.contrib import admin
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from catalog.views import ProductViewSet
from orders.views import checkout_view, stripe_webhook

router = DefaultRouter()
router.register(r'products', ProductViewSet, basename='product')

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/public/', include(router.urls)),
    path('api/public/checkout/', checkout_view),
    path('api/public/stripe/webhook/', stripe_webhook),
]
