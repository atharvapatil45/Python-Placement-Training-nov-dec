from django.db import transaction
from rest_framework import serializers

from .models import Category, MenuItem, Order, OrderItem


class CategorySerializer(serializers.ModelSerializer):
    item_count = serializers.IntegerField(source='items.count', read_only=True)

    class Meta:
        model = Category
        fields = ['id', 'name', 'item_count']


class MenuItemSerializer(serializers.ModelSerializer):
    category_name = serializers.CharField(source='category.name', read_only=True)

    class Meta:
        model = MenuItem
        fields = ['id', 'name', 'category', 'category_name', 'price', 'description', 'is_available']


class OrderItemSerializer(serializers.ModelSerializer):
    menu_item_name = serializers.CharField(source='menu_item.name', read_only=True)
    subtotal = serializers.DecimalField(max_digits=10, decimal_places=2, read_only=True)

    class Meta:
        model = OrderItem
        fields = ['id', 'menu_item', 'menu_item_name', 'quantity', 'unit_price', 'subtotal']
        read_only_fields = ['unit_price']


class OrderSerializer(serializers.ModelSerializer):
    items = OrderItemSerializer(many=True)
    total = serializers.DecimalField(max_digits=10, decimal_places=2, read_only=True)

    class Meta:
        model = Order
        fields = ['id', 'customer_name', 'table_number', 'notes', 'status', 'created_at', 'items', 'total']
        read_only_fields = ['created_at']

    def validate_items(self, items):
        if not items:
            raise serializers.ValidationError('An order needs at least one item.')
        ids = [item['menu_item'].pk for item in items]
        if len(ids) != len(set(ids)):
            raise serializers.ValidationError('Each menu item can appear only once.')
        for item in items:
            if not item['menu_item'].is_available:
                raise serializers.ValidationError(f'"{item["menu_item"].name}" is not available.')
        return items

    @transaction.atomic
    def create(self, validated_data):
        items = validated_data.pop('items')
        order = Order.objects.create(**validated_data)
        for item in items:
            OrderItem.objects.create(order=order, **item)
        return order

    @transaction.atomic
    def update(self, instance, validated_data):
        items = validated_data.pop('items', None)
        for attr, value in validated_data.items():
            setattr(instance, attr, value)
        instance.save()
        if items is not None:  # sending items replaces the whole list
            instance.items.all().delete()
            for item in items:
                OrderItem.objects.create(order=instance, **item)
        return instance
