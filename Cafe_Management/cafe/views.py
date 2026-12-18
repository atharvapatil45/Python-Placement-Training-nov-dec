from decimal import Decimal

from django.contrib import messages
from django.core.paginator import Paginator
from django.db import transaction
from django.db.models import Count, DecimalField, ExpressionWrapper, F, Q, Sum
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone
from django.views.decorators.http import require_POST

from .forms import CategoryForm, MenuItemForm, OrderForm, OrderItemFormSet
from .models import Category, MenuItem, Order, OrderItem

LINE_TOTAL = ExpressionWrapper(
    F('quantity') * F('unit_price'),
    output_field=DecimalField(max_digits=12, decimal_places=2),
)


def _revenue(order_items):
    return order_items.aggregate(total=Sum(LINE_TOTAL))['total'] or Decimal('0.00')


# ------------------------------------------------------------- dashboard
def dashboard(request):
    today = timezone.localdate()
    paid_items = OrderItem.objects.filter(order__status=Order.Status.PAID)
    top_items = (
        OrderItem.objects.exclude(order__status=Order.Status.CANCELLED)
        .values('menu_item__name')
        .annotate(sold=Sum('quantity'))
        .order_by('-sold', 'menu_item__name')[:5]
    )
    context = {
        'menu_count': MenuItem.objects.count(),
        'available_count': MenuItem.objects.filter(is_available=True).count(),
        'orders_today': Order.objects.filter(created_at__date=today).count(),
        'open_orders': Order.objects.filter(
            status__in=[Order.Status.PENDING, Order.Status.PREPARING]
        ).count(),
        'revenue_today': _revenue(paid_items.filter(order__created_at__date=today)),
        'revenue_total': _revenue(paid_items),
        'recent_orders': Order.objects.prefetch_related('items')[:5],
        'top_items': top_items,
    }
    return render(request, 'dashboard.html', context)


# ------------------------------------------------------------ categories
def category_list(request):
    categories = Category.objects.annotate(item_count=Count('items'))
    return render(request, 'category_list.html', {'categories': categories})


def category_create(request):
    form = CategoryForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, f'Category "{form.instance.name}" was added.')
        return redirect('category_list')
    return render(request, 'form.html', {
        'form': form, 'title': 'Add category', 'cancel_url': 'category_list',
    })


def category_update(request, id):
    category = get_object_or_404(Category, id=id)
    form = CategoryForm(request.POST or None, instance=category)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, f'Category "{category.name}" was updated.')
        return redirect('category_list')
    return render(request, 'form.html', {
        'form': form, 'title': 'Edit category', 'cancel_url': 'category_list',
    })


def category_delete(request, id):
    category = get_object_or_404(Category, id=id)
    count = category.items.count()
    blocked = f'This category still has {count} menu item(s). Move or delete them first.' if count else ''
    if request.method == 'POST' and not blocked:
        category.delete()
        messages.success(request, f'Category "{category.name}" was deleted.')
        return redirect('category_list')
    return render(request, 'confirm_delete.html', {
        'title': 'Delete category', 'object_name': category.name,
        'blocked': blocked, 'cancel_url': 'category_list',
    })


# ------------------------------------------------------------ menu items
def menu_list(request):
    items = MenuItem.objects.select_related('category')
    query = request.GET.get('q', '').strip()
    category_id = request.GET.get('category', '').strip()
    availability = request.GET.get('availability', '').strip()

    if query:
        items = items.filter(Q(name__icontains=query) | Q(description__icontains=query))
    if category_id.isdigit():
        items = items.filter(category_id=int(category_id))
    if availability == 'yes':
        items = items.filter(is_available=True)
    elif availability == 'no':
        items = items.filter(is_available=False)

    return render(request, 'menu_list.html', {
        'items': items,
        'categories': Category.objects.all(),
        'search_query': query,
        'selected_category': category_id,
        'availability': availability,
    })


def menu_create(request):
    form = MenuItemForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, f'"{form.instance.name}" was added to the menu.')
        return redirect('menu_list')
    return render(request, 'form.html', {
        'form': form, 'title': 'Add menu item', 'cancel_url': 'menu_list',
    })


def menu_update(request, id):
    item = get_object_or_404(MenuItem, id=id)
    form = MenuItemForm(request.POST or None, instance=item)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, f'"{item.name}" was updated.')
        return redirect('menu_list')
    return render(request, 'form.html', {
        'form': form, 'title': 'Edit menu item', 'cancel_url': 'menu_list',
    })


def menu_delete(request, id):
    item = get_object_or_404(MenuItem, id=id)
    blocked = ''
    if item.order_items.exists():
        blocked = 'This item appears in past orders, so it can\'t be deleted. Mark it unavailable instead.'
    if request.method == 'POST' and not blocked:
        item.delete()
        messages.success(request, f'"{item.name}" was deleted.')
        return redirect('menu_list')
    return render(request, 'confirm_delete.html', {
        'title': 'Delete menu item', 'object_name': item.name,
        'blocked': blocked, 'cancel_url': 'menu_list',
    })


@require_POST
def menu_toggle(request, id):
    item = get_object_or_404(MenuItem, id=id)
    item.is_available = not item.is_available
    item.save(update_fields=['is_available'])
    state = 'available' if item.is_available else 'unavailable'
    messages.success(request, f'"{item.name}" is now {state}.')
    return redirect('menu_list')


# ---------------------------------------------------------------- orders
def order_list(request):
    orders = Order.objects.prefetch_related('items')
    query = request.GET.get('q', '').strip()
    status = request.GET.get('status', '').strip()

    if status in Order.Status.values:
        orders = orders.filter(status=status)
    if query:
        condition = Q(customer_name__icontains=query)
        if query.lstrip('#').isdigit():
            condition |= Q(pk=int(query.lstrip('#')))
        orders = orders.filter(condition)

    page = Paginator(orders, 10).get_page(request.GET.get('page'))
    params = request.GET.copy()
    params.pop('page', None)
    return render(request, 'order_list.html', {
        'page': page,
        'statuses': Order.Status.choices,
        'search_query': query,
        'selected_status': status,
        'querystring': params.urlencode(),
    })


def order_detail(request, id):
    order = get_object_or_404(Order.objects.prefetch_related('items__menu_item'), id=id)
    return render(request, 'order_detail.html', {
        'order': order,
        'next_statuses': [s for s in Order.Status.choices if s[0] != order.status],
    })


def _save_order(request, order, title):
    form = OrderForm(request.POST or None, instance=order)
    formset = OrderItemFormSet(request.POST or None, instance=order)
    if request.method == 'POST' and form.is_valid() and formset.is_valid():
        with transaction.atomic():
            saved = form.save()
            formset.save()
        return saved, None
    return None, render(request, 'order_form.html', {
        'form': form, 'formset': formset, 'title': title, 'editing': bool(order.pk),
    })


def order_create(request):
    order, response = _save_order(request, Order(), 'New order')
    if response:
        return response
    messages.success(request, f'Order #{order.pk} was created.')
    return redirect('order_detail', id=order.pk)


def order_update(request, id):
    order = get_object_or_404(Order, id=id)
    saved, response = _save_order(request, order, f'Edit order #{order.pk}')
    if response:
        return response
    messages.success(request, f'Order #{saved.pk} was updated.')
    return redirect('order_detail', id=saved.pk)


@require_POST
def order_status(request, id):
    order = get_object_or_404(Order, id=id)
    new_status = request.POST.get('status', '')
    if new_status in Order.Status.values:
        order.status = new_status
        order.save(update_fields=['status'])
        messages.success(request, f'Order #{order.pk} is now {order.get_status_display().lower()}.')
    else:
        messages.error(request, 'That is not a valid status.')
    return redirect('order_detail', id=order.pk)


def order_delete(request, id):
    order = get_object_or_404(Order, id=id)
    if request.method == 'POST':
        number = order.pk
        order.delete()
        messages.success(request, f'Order #{number} was deleted.')
        return redirect('order_list')
    return render(request, 'confirm_delete.html', {
        'title': 'Delete order', 'object_name': f'order #{order.pk} for {order.customer_name}',
        'blocked': '', 'cancel_url': 'order_list',
    })
