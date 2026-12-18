from decimal import Decimal

from django.test import TestCase
from django.urls import reverse
from rest_framework.test import APITestCase

from .forms import OrderItemFormSet, MenuItemForm
from .models import Category, MenuItem, Order, OrderItem


def make_data(test):
    test.coffee = Category.objects.create(name='Coffee')
    test.snacks = Category.objects.create(name='Snacks')
    test.latte = MenuItem.objects.create(name='Latte', category=test.coffee, price=Decimal('180.00'))
    test.sandwich = MenuItem.objects.create(name='Sandwich', category=test.snacks, price=Decimal('140.00'))
    test.sold_out = MenuItem.objects.create(
        name='Brownie', category=test.snacks, price=Decimal('160.00'), is_available=False,
    )
    test.order = Order.objects.create(customer_name='Aarav', table_number=3)
    OrderItem.objects.create(order=test.order, menu_item=test.latte, quantity=2)
    OrderItem.objects.create(order=test.order, menu_item=test.sandwich, quantity=1)


def order_post(items, **extra):
    """Build POST data for the order form + item formset."""
    data = {
        'customer_name': 'Diya', 'table_number': '', 'notes': '',
        'items-TOTAL_FORMS': str(len(items) + 1), 'items-INITIAL_FORMS': '0',
        'items-MIN_NUM_FORMS': '0', 'items-MAX_NUM_FORMS': '1000',
    }
    for index, (item, quantity) in enumerate(items):
        data[f'items-{index}-menu_item'] = str(item.pk)
        data[f'items-{index}-quantity'] = str(quantity)
    data[f'items-{len(items)}-menu_item'] = ''
    data[f'items-{len(items)}-quantity'] = '1'
    data.update(extra)
    return data


class ModelTests(TestCase):
    def setUp(self):
        make_data(self)

    def test_order_total_adds_up_lines(self):
        self.assertEqual(self.order.total, Decimal('500.00'))  # 2 x 180 + 1 x 140

    def test_price_is_frozen_when_order_is_placed(self):
        self.latte.price = Decimal('999.00')
        self.latte.save()
        self.assertEqual(Order.objects.get(pk=self.order.pk).total, Decimal('500.00'))

    def test_place_label(self):
        self.assertEqual(self.order.place, 'Table 3')
        self.assertEqual(Order.objects.create(customer_name='X').place, 'Takeaway')

    def test_duplicate_item_names_in_a_category_are_rejected(self):
        form = MenuItemForm(data={'name': 'Latte', 'category': self.coffee.pk, 'price': '100'})
        self.assertFalse(form.is_valid())

    def test_zero_price_is_rejected(self):
        form = MenuItemForm(data={'name': 'Free', 'category': self.coffee.pk, 'price': '0'})
        self.assertFalse(form.is_valid())
        self.assertIn('price', form.errors)


class FormsetTests(TestCase):
    def setUp(self):
        make_data(self)

    def formset(self, items):
        return OrderItemFormSet(order_post(items), instance=Order(), prefix='items')

    def test_valid_order(self):
        self.assertTrue(self.formset([(self.latte, 1)]).is_valid())

    def test_order_needs_an_item(self):
        formset = self.formset([])
        self.assertFalse(formset.is_valid())
        self.assertIn('Add at least one item', str(formset.non_form_errors()))

    def test_same_item_twice_is_rejected(self):
        self.assertFalse(self.formset([(self.latte, 1), (self.latte, 2)]).is_valid())

    def test_unavailable_item_cannot_be_chosen(self):
        self.assertFalse(self.formset([(self.sold_out, 1)]).is_valid())


class DashboardTests(TestCase):
    def setUp(self):
        make_data(self)

    def test_dashboard_numbers(self):
        self.order.status = Order.Status.PAID
        self.order.save()
        response = self.client.get(reverse('dashboard'))
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.context['menu_count'], 3)
        self.assertEqual(response.context['available_count'], 2)
        self.assertEqual(response.context['orders_today'], 1)
        self.assertEqual(response.context['revenue_total'], Decimal('500.00'))
        self.assertEqual(response.context['revenue_today'], Decimal('500.00'))
        self.assertEqual(response.context['open_orders'], 0)
        self.assertEqual(response.context['top_items'][0]['menu_item__name'], 'Latte')

    def test_unpaid_orders_are_not_revenue(self):
        response = self.client.get(reverse('dashboard'))
        self.assertEqual(response.context['revenue_total'], Decimal('0.00'))
        self.assertEqual(response.context['open_orders'], 1)


class CategoryViewTests(TestCase):
    def setUp(self):
        make_data(self)

    def test_list_shows_item_counts(self):
        response = self.client.get(reverse('category_list'))
        counts = {c.name: c.item_count for c in response.context['categories']}
        self.assertEqual(counts, {'Coffee': 1, 'Snacks': 2})

    def test_create_update_delete(self):
        self.client.post(reverse('category_create'), {'name': 'Desserts'})
        dessert = Category.objects.get(name='Desserts')
        self.client.post(reverse('category_update', args=[dessert.pk]), {'name': 'Sweets'})
        dessert.refresh_from_db()
        self.assertEqual(dessert.name, 'Sweets')
        response = self.client.post(reverse('category_delete', args=[dessert.pk]))
        self.assertRedirects(response, reverse('category_list'))
        self.assertFalse(Category.objects.filter(pk=dessert.pk).exists())

    def test_category_with_items_cannot_be_deleted(self):
        self.client.post(reverse('category_delete', args=[self.coffee.pk]))
        self.assertTrue(Category.objects.filter(pk=self.coffee.pk).exists())

    def test_duplicate_category_rejected(self):
        response = self.client.post(reverse('category_create'), {'name': 'Coffee'})
        self.assertEqual(response.status_code, 200)
        self.assertEqual(Category.objects.filter(name='Coffee').count(), 1)


class MenuViewTests(TestCase):
    def setUp(self):
        make_data(self)

    def names(self, **params):
        response = self.client.get(reverse('menu_list'), params)
        return [item.name for item in response.context['items']]

    def test_search_and_filters(self):
        self.assertEqual(sorted(self.names()), ['Brownie', 'Latte', 'Sandwich'])
        self.assertEqual(self.names(q='latt'), ['Latte'])
        self.assertEqual(sorted(self.names(category=self.snacks.pk)), ['Brownie', 'Sandwich'])
        self.assertEqual(self.names(availability='no'), ['Brownie'])
        self.assertNotIn('Brownie', self.names(availability='yes'))

    def test_create_item(self):
        response = self.client.post(reverse('menu_create'), {
            'name': 'Mocha', 'category': self.coffee.pk, 'price': '210', 'is_available': 'on',
        })
        self.assertRedirects(response, reverse('menu_list'))
        self.assertEqual(MenuItem.objects.get(name='Mocha').price, Decimal('210.00'))

    def test_update_item(self):
        self.client.post(reverse('menu_update', args=[self.latte.pk]), {
            'name': 'Latte', 'category': self.coffee.pk, 'price': '195', 'is_available': 'on',
        })
        self.latte.refresh_from_db()
        self.assertEqual(self.latte.price, Decimal('195.00'))

    def test_toggle_availability(self):
        self.client.post(reverse('menu_toggle', args=[self.latte.pk]))
        self.latte.refresh_from_db()
        self.assertFalse(self.latte.is_available)

    def test_toggle_needs_post(self):
        response = self.client.get(reverse('menu_toggle', args=[self.latte.pk]))
        self.assertEqual(response.status_code, 405)

    def test_item_in_an_order_cannot_be_deleted(self):
        self.client.post(reverse('menu_delete', args=[self.latte.pk]))
        self.assertTrue(MenuItem.objects.filter(pk=self.latte.pk).exists())

    def test_unused_item_can_be_deleted(self):
        response = self.client.post(reverse('menu_delete', args=[self.sold_out.pk]))
        self.assertRedirects(response, reverse('menu_list'))
        self.assertFalse(MenuItem.objects.filter(pk=self.sold_out.pk).exists())


class OrderViewTests(TestCase):
    def setUp(self):
        make_data(self)

    def test_list_and_filters(self):
        Order.objects.create(customer_name='Meera', status=Order.Status.PAID)
        response = self.client.get(reverse('order_list'))
        self.assertEqual(response.context['page'].paginator.count, 2)
        response = self.client.get(reverse('order_list'), {'status': 'PAID'})
        self.assertEqual([o.customer_name for o in response.context['page']], ['Meera'])
        response = self.client.get(reverse('order_list'), {'q': 'aar'})
        self.assertEqual([o.customer_name for o in response.context['page']], ['Aarav'])
        response = self.client.get(reverse('order_list'), {'q': str(self.order.pk)})
        self.assertEqual(response.context['page'].paginator.count, 1)

    def test_list_is_paginated(self):
        for number in range(12):
            Order.objects.create(customer_name=f'Guest {number}')
        response = self.client.get(reverse('order_list'))
        self.assertEqual(len(response.context['page']), 10)
        self.assertTrue(response.context['page'].has_next())

    def test_detail_shows_total(self):
        response = self.client.get(reverse('order_detail', args=[self.order.pk]))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, '500.00')
        self.assertContains(response, 'Latte')

    def test_detail_404(self):
        self.assertEqual(self.client.get(reverse('order_detail', args=[999])).status_code, 404)

    def test_create_order(self):
        response = self.client.post(reverse('order_create'), order_post([(self.latte, 2), (self.sandwich, 1)]))
        order = Order.objects.get(customer_name='Diya')
        self.assertRedirects(response, reverse('order_detail', args=[order.pk]))
        self.assertEqual(order.items.count(), 2)
        self.assertEqual(order.total, Decimal('500.00'))
        self.assertEqual(order.status, Order.Status.PENDING)

    def test_order_without_items_is_rejected(self):
        response = self.client.post(reverse('order_create'), order_post([]))
        self.assertEqual(response.status_code, 200)
        self.assertFalse(Order.objects.filter(customer_name='Diya').exists())

    def test_update_order_replaces_items(self):
        first, second = self.order.items.all()
        data = {
            'customer_name': 'Aarav', 'table_number': '3', 'notes': 'Less sugar',
            'items-TOTAL_FORMS': '3', 'items-INITIAL_FORMS': '2',
            'items-MIN_NUM_FORMS': '0', 'items-MAX_NUM_FORMS': '1000',
            'items-0-id': first.pk, 'items-0-order': self.order.pk,
            'items-0-menu_item': self.latte.pk, 'items-0-quantity': '3',
            'items-1-id': second.pk, 'items-1-order': self.order.pk,
            'items-1-menu_item': self.sandwich.pk, 'items-1-quantity': '1', 'items-1-DELETE': 'on',
            'items-2-menu_item': '', 'items-2-quantity': '1',
        }
        response = self.client.post(reverse('order_update', args=[self.order.pk]), data)
        self.assertRedirects(response, reverse('order_detail', args=[self.order.pk]))
        self.order.refresh_from_db()
        self.assertEqual(self.order.notes, 'Less sugar')
        self.assertEqual(self.order.items.count(), 1)
        self.assertEqual(self.order.total, Decimal('540.00'))

    def test_status_change(self):
        self.client.post(reverse('order_status', args=[self.order.pk]), {'status': 'PAID'})
        self.order.refresh_from_db()
        self.assertEqual(self.order.status, Order.Status.PAID)

    def test_invalid_status_is_ignored(self):
        self.client.post(reverse('order_status', args=[self.order.pk]), {'status': 'NOPE'})
        self.order.refresh_from_db()
        self.assertEqual(self.order.status, Order.Status.PENDING)

    def test_delete_order(self):
        response = self.client.post(reverse('order_delete', args=[self.order.pk]))
        self.assertRedirects(response, reverse('order_list'))
        self.assertFalse(Order.objects.filter(pk=self.order.pk).exists())
        self.assertEqual(OrderItem.objects.count(), 0)


class ApiTests(APITestCase):
    def setUp(self):
        make_data(self)

    def test_menu_list_and_filters(self):
        self.assertEqual(len(self.client.get('/api/menu/').json()), 3)
        self.assertEqual(len(self.client.get('/api/menu/', {'search': 'latte'}).json()), 1)
        self.assertEqual(len(self.client.get('/api/menu/', {'available': 'true'}).json()), 2)
        self.assertEqual(len(self.client.get('/api/menu/', {'category': self.snacks.pk}).json()), 2)

    def test_create_menu_item(self):
        response = self.client.post('/api/menu/', {
            'name': 'Mocha', 'category': self.coffee.pk, 'price': '210.00',
        }, format='json')
        self.assertEqual(response.status_code, 201)

    def test_negative_price_rejected(self):
        response = self.client.post('/api/menu/', {
            'name': 'Bad', 'category': self.coffee.pk, 'price': '-5',
        }, format='json')
        self.assertEqual(response.status_code, 400)

    def test_used_menu_item_returns_409(self):
        response = self.client.delete(f'/api/menu/{self.latte.pk}/')
        self.assertEqual(response.status_code, 409)

    def test_category_with_items_returns_409(self):
        self.assertEqual(self.client.delete(f'/api/categories/{self.coffee.pk}/').status_code, 409)

    def test_order_detail_has_items_and_total(self):
        data = self.client.get(f'/api/orders/{self.order.pk}/').json()
        self.assertEqual(len(data['items']), 2)
        self.assertEqual(Decimal(data['total']), Decimal('500.00'))
        self.assertEqual(data['items'][0]['menu_item_name'], 'Latte')

    def test_create_order_with_items(self):
        response = self.client.post('/api/orders/', {
            'customer_name': 'Kabir', 'table_number': 5,
            'items': [{'menu_item': self.latte.pk, 'quantity': 2}, {'menu_item': self.sandwich.pk, 'quantity': 1}],
        }, format='json')
        self.assertEqual(response.status_code, 201)
        self.assertEqual(Decimal(response.json()['total']), Decimal('500.00'))

    def test_order_needs_items(self):
        response = self.client.post('/api/orders/', {'customer_name': 'K', 'items': []}, format='json')
        self.assertEqual(response.status_code, 400)

    def test_unavailable_item_rejected(self):
        response = self.client.post('/api/orders/', {
            'customer_name': 'K', 'items': [{'menu_item': self.sold_out.pk, 'quantity': 1}],
        }, format='json')
        self.assertEqual(response.status_code, 400)

    def test_update_status_only(self):
        response = self.client.patch(f'/api/orders/{self.order.pk}/', {'status': 'SERVED'}, format='json')
        self.assertEqual(response.status_code, 200)
        self.order.refresh_from_db()
        self.assertEqual(self.order.status, 'SERVED')
        self.assertEqual(self.order.items.count(), 2)

    def test_filter_orders_by_status(self):
        Order.objects.create(customer_name='Done', status='PAID')
        self.assertEqual(len(self.client.get('/api/orders/', {'status': 'paid'}).json()), 1)

    def test_delete_order(self):
        self.assertEqual(self.client.delete(f'/api/orders/{self.order.pk}/').status_code, 204)
