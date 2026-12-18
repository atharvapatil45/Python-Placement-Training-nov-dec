from django.db.models import Q
from django.db.models.deletion import ProtectedError
from rest_framework import status, viewsets
from rest_framework.response import Response

from .models import Category, MenuItem, Order
from .serializers import CategorySerializer, MenuItemSerializer, OrderSerializer


class ProtectedDeleteMixin:
    """Return 409 instead of a server error when a record is still in use."""

    def destroy(self, request, *args, **kwargs):
        try:
            return super().destroy(request, *args, **kwargs)
        except ProtectedError:
            return Response(
                {'detail': 'Cannot delete: this record is still used by other records.'},
                status=status.HTTP_409_CONFLICT,
            )


class CategoryViewSet(ProtectedDeleteMixin, viewsets.ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer


class MenuItemViewSet(ProtectedDeleteMixin, viewsets.ModelViewSet):
    queryset = MenuItem.objects.select_related('category')
    serializer_class = MenuItemSerializer

    def get_queryset(self):
        queryset = super().get_queryset()
        params = self.request.query_params
        search = params.get('search', '').strip()
        category = params.get('category', '').strip()
        available = params.get('available', '').strip().lower()
        if search:
            queryset = queryset.filter(Q(name__icontains=search) | Q(description__icontains=search))
        if category.isdigit():
            queryset = queryset.filter(category_id=int(category))
        if available in ('true', 'false'):
            queryset = queryset.filter(is_available=(available == 'true'))
        return queryset


class OrderViewSet(viewsets.ModelViewSet):
    queryset = Order.objects.prefetch_related('items__menu_item')
    serializer_class = OrderSerializer

    def get_queryset(self):
        queryset = super().get_queryset()
        params = self.request.query_params
        order_status = params.get('status', '').strip().upper()
        search = params.get('search', '').strip()
        if order_status in Order.Status.values:
            queryset = queryset.filter(status=order_status)
        if search:
            queryset = queryset.filter(customer_name__icontains=search)
        return queryset
