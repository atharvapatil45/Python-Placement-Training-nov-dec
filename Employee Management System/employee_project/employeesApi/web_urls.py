from django.urls import path

from .views import (
    DepartmentCreateView,
    DepartmentDeleteView,
    DepartmentListView,
    DepartmentUpdateView,
    EmployeeCreateView,
    EmployeeDeleteView,
    EmployeeListView,
    EmployeeUpdateView,
)

urlpatterns = [
    path("", EmployeeListView.as_view(), name="employee-list"),
    path("employees/create/", EmployeeCreateView.as_view(), name="employee-create"),
    path("employees/<int:pk>/edit/", EmployeeUpdateView.as_view(), name="employee-update"),
    path("employees/<int:pk>/delete/", EmployeeDeleteView.as_view(), name="employee-delete"),
    path("departments/", DepartmentListView.as_view(), name="department-list"),
    path("departments/create/", DepartmentCreateView.as_view(), name="department-create"),
    path("departments/<int:pk>/edit/", DepartmentUpdateView.as_view(), name="department-update"),
    path("departments/<int:pk>/delete/", DepartmentDeleteView.as_view(), name="department-delete"),
]
