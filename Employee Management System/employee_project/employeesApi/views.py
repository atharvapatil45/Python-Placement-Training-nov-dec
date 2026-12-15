from decimal import Decimal

from django.contrib import messages
from django.contrib.messages.views import SuccessMessageMixin
from django.db.models import Count, Q, Sum
from django.urls import reverse_lazy
from django.views.generic import (
    CreateView,
    DeleteView,
    ListView,
    UpdateView,
)
from rest_framework import viewsets

from .forms import DepartmentForm, EmployeeForm
from .models import Department, Employee
from .serializers import DepartmentSerializer, EmployeeSerializer


class DepartmentViewSet(viewsets.ModelViewSet):
    """REST API ViewSet providing CRUD endpoints for departments."""

    queryset = Department.objects.all().order_by("id")
    serializer_class = DepartmentSerializer

    def get_queryset(self):
        queryset = super().get_queryset()
        search = self.request.query_params.get("search", "").strip()
        if search:
            queryset = queryset.filter(name__icontains=search)
        return queryset


class EmployeeViewSet(viewsets.ModelViewSet):
    """REST API ViewSet providing CRUD endpoints for employees."""

    queryset = Employee.objects.select_related("department").all().order_by("id")
    serializer_class = EmployeeSerializer

    def get_queryset(self):
        queryset = super().get_queryset()
        department_id = self.request.query_params.get("department", "").strip()
        search = self.request.query_params.get("search", "").strip()
        if department_id.isdigit():
            queryset = queryset.filter(department_id=int(department_id))
        if search:
            queryset = queryset.filter(
                Q(name__icontains=search)
                | Q(email__icontains=search)
                | Q(department__name__icontains=search)
            )
        return queryset


class FormPageMixin(SuccessMessageMixin):
    """Shared mixin adding page metadata and success messages to form views."""

    page_title = ""
    page_subtitle = ""
    submit_label = "Save"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["page_title"] = self.page_title
        context["page_subtitle"] = self.page_subtitle
        context["submit_label"] = self.submit_label
        return context


class DeleteMessageMixin:
    """Shared mixin adding a flash success message on delete confirmation."""

    delete_message = '"{name}" was deleted.'

    def form_valid(self, form):
        label = str(self.object)
        response = super().form_valid(form)
        messages.success(self.request, self.delete_message.format(name=label))
        return response


class EmployeeListView(ListView):
    """Display employees with search, department filter, and summary metrics."""

    model = Employee
    template_name = "employees/employee_list.html"
    context_object_name = "employees"

    def get_queryset(self):
        queryset = Employee.objects.select_related("department").order_by("id")
        query = self.request.GET.get("q", "").strip()
        department_id = self.request.GET.get("department", "").strip()

        if department_id.isdigit():
            queryset = queryset.filter(department_id=int(department_id))
        if query:
            queryset = queryset.filter(
                Q(name__icontains=query)
                | Q(email__icontains=query)
                | Q(department__name__icontains=query)
            )
        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        all_employees = Employee.objects.all()
        filtered_employees = context["employees"]

        context["departments"] = Department.objects.order_by("name")
        context["search_query"] = self.request.GET.get("q", "").strip()
        context["selected_department"] = self.request.GET.get("department", "").strip()
        context["overall_employee_count"] = all_employees.count()
        context["total_departments"] = context["departments"].count()
        context["total_payroll"] = (
            all_employees.aggregate(total=Sum("salary"))["total"] or Decimal("0.00")
        )
        context["filtered_payroll"] = (
            filtered_employees.aggregate(total=Sum("salary"))["total"] or Decimal("0.00")
        )
        return context


class EmployeeCreateView(FormPageMixin, CreateView):
    """Create a new employee record via HTML form."""

    model = Employee
    form_class = EmployeeForm
    template_name = "employees/employee_form.html"
    success_url = reverse_lazy("employee-list")
    success_message = 'Employee "%(name)s" was added.'
    page_title = "Add Employee"
    page_subtitle = "Create a new employee profile and assign a department."
    submit_label = "Create Employee"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["has_departments"] = Department.objects.exists()
        return context


class EmployeeUpdateView(FormPageMixin, UpdateView):
    """Update an existing employee record via HTML form."""

    model = Employee
    form_class = EmployeeForm
    template_name = "employees/employee_form.html"
    success_url = reverse_lazy("employee-list")
    success_message = 'Employee "%(name)s" was updated.'
    page_title = "Edit Employee"
    page_subtitle = "Update employee contact information, department, or salary."
    submit_label = "Save Changes"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["has_departments"] = Department.objects.exists()
        return context


class EmployeeDeleteView(DeleteMessageMixin, DeleteView):
    """Confirm and delete an employee record."""

    model = Employee
    template_name = "employees/employee_confirm_delete.html"
    context_object_name = "employee"
    success_url = reverse_lazy("employee-list")
    delete_message = 'Employee "{name}" was deleted.'


class DepartmentListView(ListView):
    """Display all departments along with assigned employee counts."""

    model = Department
    template_name = "employees/department_list.html"
    context_object_name = "departments"

    def get_queryset(self):
        return Department.objects.annotate(employee_count=Count("employees")).order_by("id")


class DepartmentCreateView(FormPageMixin, CreateView):
    """Create a new department via HTML form."""

    model = Department
    form_class = DepartmentForm
    template_name = "employees/department_form.html"
    success_url = reverse_lazy("department-list")
    success_message = 'Department "%(name)s" was created.'
    page_title = "Add Department"
    page_subtitle = "Create a department so employees can be assigned to it."
    submit_label = "Create Department"


class DepartmentUpdateView(FormPageMixin, UpdateView):
    """Rename an existing department via HTML form."""

    model = Department
    form_class = DepartmentForm
    template_name = "employees/department_form.html"
    success_url = reverse_lazy("department-list")
    success_message = 'Department "%(name)s" was updated.'
    page_title = "Edit Department"
    page_subtitle = "Update the department name."
    submit_label = "Save Changes"


class DepartmentDeleteView(DeleteMessageMixin, DeleteView):
    """Confirm and delete a department (with cascade warning for employees)."""

    model = Department
    template_name = "employees/department_confirm_delete.html"
    context_object_name = "department"
    success_url = reverse_lazy("department-list")
    delete_message = 'Department "{name}" was deleted.'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["employee_count"] = self.object.employees.count()
        return context