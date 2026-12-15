from decimal import Decimal

from django import forms

from .models import Department, Employee


class DepartmentForm(forms.ModelForm):
    """Styled ModelForm for creating and updating departments."""

    class Meta:
        model = Department
        fields = ["name"]
        widgets = {
            "name": forms.TextInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "e.g. Engineering",
                    "maxlength": 100,
                    "autofocus": True,
                }
            ),
        }

    def clean_name(self):
        name = self.cleaned_data.get("name", "").strip()
        if not name:
            raise forms.ValidationError("Department name cannot be blank.")
        return name


class EmployeeForm(forms.ModelForm):
    """Styled ModelForm for creating and updating employees."""

    class Meta:
        model = Employee
        fields = ["name", "email", "department", "salary"]
        widgets = {
            "name": forms.TextInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "e.g. Priya Sharma",
                    "maxlength": 100,
                }
            ),
            "email": forms.EmailInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "e.g. priya@company.com",
                }
            ),
            "department": forms.Select(
                attrs={
                    "class": "form-control",
                }
            ),
            "salary": forms.NumberInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "e.g. 75000.00",
                    "step": "0.01",
                    "min": "0",
                }
            ),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["department"].empty_label = "Select a department"
        self.fields["department"].queryset = Department.objects.order_by("name")

    def clean_name(self):
        name = self.cleaned_data.get("name", "").strip()
        if not name:
            raise forms.ValidationError("Employee name cannot be blank.")
        return name

    def clean_email(self):
        return self.cleaned_data.get("email", "").strip()

    def clean_salary(self):
        salary = self.cleaned_data.get("salary")
        if salary is not None and salary < Decimal("0.00"):
            raise forms.ValidationError("Salary cannot be negative.")
        return salary
