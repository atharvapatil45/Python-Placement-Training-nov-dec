from decimal import Decimal

from django.core.validators import MinValueValidator
from django.db import models


class Category(models.Model):
    name = models.CharField(max_length=60, unique=True)

    class Meta:
        ordering = ['name']
        verbose_name_plural = 'categories'

    def __str__(self):
        return self.name


class MenuItem(models.Model):
    name = models.CharField(max_length=100)
    category = models.ForeignKey(Category, on_delete=models.PROTECT, related_name='items')
    price = models.DecimalField(
        max_digits=8,
        decimal_places=2,
        validators=[MinValueValidator(Decimal('0.01'))],
    )
    description = models.CharField(max_length=200, blank=True)
    is_available = models.BooleanField(default=True)

    class Meta:
        ordering = ['category__name', 'name']
        constraints = [
            models.UniqueConstraint(fields=['name', 'category'], name='unique_item_per_category'),
        ]

    def __str__(self):
        return self.name


class Order(models.Model):
    class Status(models.TextChoices):
        PENDING = 'PENDING', 'Pending'
        PREPARING = 'PREPARING', 'Preparing'
        SERVED = 'SERVED', 'Served'
        PAID = 'PAID', 'Paid'
        CANCELLED = 'CANCELLED', 'Cancelled'

    customer_name = models.CharField(max_length=100)
    table_number = models.PositiveIntegerField(
        null=True, blank=True, validators=[MinValueValidator(1)],
        help_text='Leave empty for takeaway.',
    )
    notes = models.CharField(max_length=200, blank=True)
    status = models.CharField(max_length=10, choices=Status.choices, default=Status.PENDING)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at', '-id']

    def __str__(self):
        return f'Order #{self.pk} - {self.customer_name}'

    @property
    def total(self):
        return sum((item.subtotal for item in self.items.all()), Decimal('0.00'))

    @property
    def place(self):
        return f'Table {self.table_number}' if self.table_number else 'Takeaway'


class OrderItem(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name='items')
    menu_item = models.ForeignKey(MenuItem, on_delete=models.PROTECT, related_name='order_items')
    quantity = models.PositiveIntegerField(default=1, validators=[MinValueValidator(1)])
    # Price at the time of ordering, so later menu price changes don't rewrite old bills.
    unit_price = models.DecimalField(max_digits=8, decimal_places=2, null=True, blank=True, editable=False)

    class Meta:
        ordering = ['id']
        constraints = [
            models.UniqueConstraint(fields=['order', 'menu_item'], name='unique_item_per_order'),
        ]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._original_menu_item_id = self.menu_item_id

    def __str__(self):
        return f'{self.quantity} x {self.menu_item}'

    @property
    def subtotal(self):
        price = self.unit_price if self.unit_price is not None else self.menu_item.price
        return price * self.quantity

    def save(self, *args, **kwargs):
        if self.unit_price is None or self.menu_item_id != self._original_menu_item_id:
            self.unit_price = self.menu_item.price
        super().save(*args, **kwargs)
        self._original_menu_item_id = self.menu_item_id
