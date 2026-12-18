from django import forms
from django.core.exceptions import ValidationError
from django.db.models import Q

from .models import Category, MenuItem, Order, OrderItem


class CategoryForm(forms.ModelForm):
    class Meta:
        model = Category
        fields = ['name']
        widgets = {'name': forms.TextInput(attrs={'placeholder': 'e.g. Hot coffee'})}


class MenuItemForm(forms.ModelForm):
    class Meta:
        model = MenuItem
        fields = ['name', 'category', 'price', 'description', 'is_available']
        widgets = {
            'name': forms.TextInput(attrs={'placeholder': 'e.g. Cappuccino'}),
            'price': forms.NumberInput(attrs={'step': '0.01', 'min': '0.01', 'placeholder': 'e.g. 180'}),
            'description': forms.TextInput(attrs={'placeholder': 'Optional, shown on the menu'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['category'].empty_label = 'Select a category'


class OrderForm(forms.ModelForm):
    class Meta:
        model = Order
        fields = ['customer_name', 'table_number', 'notes']
        widgets = {
            'customer_name': forms.TextInput(attrs={'placeholder': 'e.g. Aarav'}),
            'table_number': forms.NumberInput(attrs={'min': '1', 'placeholder': 'Empty for takeaway'}),
            'notes': forms.TextInput(attrs={'placeholder': 'e.g. Less sugar'}),
        }


class OrderItemForm(forms.ModelForm):
    class Meta:
        model = OrderItem
        fields = ['menu_item', 'quantity']
        widgets = {'quantity': forms.NumberInput(attrs={'min': '1'})}

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        usable = Q(is_available=True)
        if self.instance and self.instance.menu_item_id:
            usable |= Q(pk=self.instance.menu_item_id)  # keep an item that was later switched off
        field = self.fields['menu_item']
        field.queryset = MenuItem.objects.filter(usable).select_related('category')
        field.empty_label = 'Select an item'
        field.label_from_instance = lambda obj: f'{obj.name} - \u20b9{obj.price:.2f}'
        self.fields['quantity'].initial = 1


class BaseOrderItemFormSet(forms.BaseInlineFormSet):
    def clean(self):
        super().clean()  # also rejects the same item listed twice
        if any(self.errors):
            return
        chosen = [
            form for form in self.forms
            if form.cleaned_data.get('menu_item') and not form.cleaned_data.get('DELETE')
        ]
        if not chosen:
            raise ValidationError('Add at least one item to the order.')


OrderItemFormSet = forms.inlineformset_factory(
    Order, OrderItem,
    form=OrderItemForm,
    formset=BaseOrderItemFormSet,
    extra=6,
    can_delete=True,
    can_delete_extra=False,
)
