
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import BookViewSet, book_list, book_add, book_edit, book_delete

router = DefaultRouter()
router.register(r'books', BookViewSet, basename='book')

urlpatterns = [
    path('', book_list, name='book_list'),
    path('add/', book_add, name='book_add'),
    path('edit/<int:pk>/', book_edit, name='book_edit'),
    path('delete/<int:pk>/', book_delete, name='book_delete'),
    path('api/', include(router.urls)),
]