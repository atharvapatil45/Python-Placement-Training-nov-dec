from decimal import Decimal

from rest_framework import serializers

from .models import Department, Employee


def _validate_non_blank(value, field_label):
    """Strip surrounding whitespace and ensure the value is not empty."""
    cleaned = value.strip()
    if not cleaned:
        raise serializers.ValidationError(f"{field_label} cannot be blank.")
    return cleaned


class DepartmentSerializer(serializers.ModelSerializer):
    """Serializer for Department CRUD operations."""

    class Meta:
        model = Department
        fields = ["id", "name"]

    def validate_name(self, value):
        return _validate_non_blank(value, "Department name")


class EmployeeSerializer(serializers.ModelSerializer):
    """Serializer for Employee CRUD operations with read-only department name."""

    department_name = serializers.CharField(source="department.name", read_only=True)

    class Meta:
        model = Employee
        fields = ["id", "name", "email", "department", "department_name", "salary"]

    def validate_name(self, value):
        return _validate_non_blank(value, "Employee name")

    def validate_email(self, value):
        return value.strip()

    def validate_salary(self, value):
        if value < Decimal("0.00"):
            raise serializers.ValidationError("Salary cannot be negative.")
        return value