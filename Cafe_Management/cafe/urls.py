from django.urls import include, path
from rest_framework.routers import DefaultRouter

from . import api_views, views

router = DefaultRouter()
router.register(r'categories', api_views.CategoryViewSet, basename='category')
router.register(r'menu', api_views.MenuItemViewSet, basename='menu')
router.register(r'orders', api_views.OrderViewSet, basename='order')

urlpatterns = [
    path('', views.dashboard, name='dashboard'),

    path('categories/', views.category_list, name='category_list'),
    path('categories/add/', views.category_create, name='category_create'),
    path('categories/<int:id>/edit/', views.category_update, name='category_update'),
    path('categories/<int:id>/delete/', views.category_delete, name='category_delete'),

    path('menu/', views.menu_list, name='menu_list'),
    path('menu/add/', views.menu_create, name='menu_create'),
    path('menu/<int:id>/edit/', views.menu_update, name='menu_update'),
    path('menu/<int:id>/delete/', views.menu_delete, name='menu_delete'),
    path('menu/<int:id>/toggle/', views.menu_toggle, name='menu_toggle'),

    path('orders/', views.order_list, name='order_list'),
    path('orders/new/', views.order_create, name='order_create'),
    path('orders/<int:id>/', views.order_detail, name='order_detail'),
    path('orders/<int:id>/edit/', views.order_update, name='order_update'),
    path('orders/<int:id>/status/', views.order_status, name='order_status'),
    path('orders/<int:id>/delete/', views.order_delete, name='order_delete'),

    path('api/', include(router.urls)),
]
