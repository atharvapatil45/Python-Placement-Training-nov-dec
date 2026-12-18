from datetime import timedelta
from decimal import Decimal

from django.core.management.base import BaseCommand
from django.db import transaction
from django.utils import timezone

from cafe.models import Category, MenuItem, Order, OrderItem

MENU = {
    'Hot coffee': [
        ('Espresso', '120', 'Double shot'),
        ('Cappuccino', '180', 'Espresso, steamed milk, foam'),
        ('Filter coffee', '110', 'South Indian style'),
    ],
    'Cold drinks': [
        ('Cold coffee', '200', 'Blended with ice cream'),
        ('Iced tea', '150', 'Lemon or peach'),
        ('Mango smoothie', '190', ''),
    ],
    'Snacks': [
        ('Veg sandwich', '140', 'Grilled, with green chutney'),
        ('Paneer wrap', '220', ''),
        ('French fries', '130', ''),
    ],
    'Desserts': [
        ('Chocolate brownie', '160', 'Served warm'),
        ('Cheesecake slice', '240', ''),
        ('Waffle', '210', 'With maple syrup'),
    ],
}

ORDERS = [
    ('Aarav', 3, 'PAID', [('Cappuccino', 2), ('Veg sandwich', 1)], 1),
    ('Diya', None, 'PAID', [('Cold coffee', 1), ('Chocolate brownie', 1)], 1),
    ('Kabir', 5, 'SERVED', [('Espresso', 2), ('French fries', 1)], 0),
    ('Meera', 2, 'PREPARING', [('Mango smoothie', 1), ('Paneer wrap', 1)], 0),
    ('Rohan', None, 'PENDING', [('Filter coffee', 2), ('Waffle', 1)], 0),
    ('Sara', 4, 'CANCELLED', [('Iced tea', 1)], 0),
]


class Command(BaseCommand):
    help = 'Add demo categories, menu items and orders (safe to run more than once).'

    @transaction.atomic
    def handle(self, *args, **options):
        for category_name, items in MENU.items():
            category, _ = Category.objects.get_or_create(name=category_name)
            for name, price, description in items:
                MenuItem.objects.get_or_create(
                    name=name, category=category,
                    defaults={'price': Decimal(price), 'description': description},
                )

        if Order.objects.exists():
            self.stdout.write('Orders already exist, so no demo orders were added.')
        else:
            for customer, table, status, lines, days_ago in ORDERS:
                order = Order.objects.create(customer_name=customer, table_number=table, status=status)
                for item_name, quantity in lines:
                    OrderItem.objects.create(
                        order=order, menu_item=MenuItem.objects.get(name=item_name), quantity=quantity,
                    )
                if days_ago:
                    Order.objects.filter(pk=order.pk).update(
                        created_at=timezone.now() - timedelta(days=days_ago),
                    )
            self.stdout.write('Added demo orders.')

        self.stdout.write(self.style.SUCCESS(
            f'Menu: {MenuItem.objects.count()} items in {Category.objects.count()} categories.'
        ))
