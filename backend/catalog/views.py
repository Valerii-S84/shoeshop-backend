from rest_framework import viewsets
from .models import Product
from .serializers import ProductSerializer
from rest_framework.filters import OrderingFilter
from rest_framework.response import Response
from rest_framework.decorators import action

class ProductViewSet(viewsets.ReadOnlyModelViewSet):
    serializer_class=ProductSerializer
    filter_backends=[OrderingFilter]
    ordering_fields=['id','title','brand']
    queryset=Product.objects.prefetch_related('variants','images').all()

    @action(detail=False, methods=['get'])
    def by_size(self, request):
        size=request.query_params.get('size')
        if not size:
            return Response({'detail':'size param required'}, status=400)
        qs=self.get_queryset().filter(variants__size_eu=size).distinct()
        page=self.paginate_queryset(qs)
        if page is not None:
            ser=self.get_serializer(page, many=True)
            return self.get_paginated_response(ser.data)
        return Response(self.get_serializer(qs, many=True).data)
