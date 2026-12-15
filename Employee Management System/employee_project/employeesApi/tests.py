from decimal import Decimal

from django.core.exceptions import ValidationError
from django.db import IntegrityError, transaction
from django.test import TestCase
from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase

from .models import Department, Employee


class ModelTests(TestCase):
    """Tests for Department and Employee model behavior and constraints."""

    def test_department_and_employee_str_and_cascade(self):
        dept = Department.objects.create(name="Engineering")
        emp = Employee.objects.create(
            name="Aarav Mehta",
            email="aarav@example.com",
            department=dept,
            salary=Decimal("85000.00"),
        )
        self.assertEqual(str(dept), "Engineering")
        self.assertEqual(str(emp), "Aarav Mehta")

        dept.delete()
        self.assertEqual(Employee.objects.count(), 0)

    def test_unique_constraints(self):
        dept = Department.objects.create(name="Finance")
        with self.assertRaises(IntegrityError):
            with transaction.atomic():
                Department.objects.create(name="Finance")

        Employee.objects.create(
            name="Neha Rao",
            email="neha@example.com",
            department=dept,
            salary=Decimal("60000.00"),
        )
        with self.assertRaises(IntegrityError):
            with transaction.atomic():
                Employee.objects.create(
                    name="Another Neha",
                    email="neha@example.com",
                    department=dept,
                    salary=Decimal("62000.00"),
                )

    def test_negative_salary_fails_full_clean(self):
        dept = Department.objects.create(name="HR")
        emp = Employee(
            name="Invalid Salary",
            email="invalid@example.com",
            department=dept,
            salary=Decimal("-100.00"),
        )
        with self.assertRaises(ValidationError):
            emp.full_clean()


class ApiTests(APITestCase):
    """Integration tests for DRF Department and Employee endpoints."""

    def setUp(self):
        self.eng = Department.objects.create(name="Engineering")
        self.hr = Department.objects.create(name="Human Resources")
        self.employee = Employee.objects.create(
            name="Priya Nair",
            email="priya@example.com",
            department=self.eng,
            salary=Decimal("92000.50"),
        )

    def test_api_root(self):
        response = self.client.get("/api/")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn("departments", response.data)
        self.assertIn("employees", response.data)

    def test_department_crud_and_validation(self):
        list_resp = self.client.get("/api/departments/")
        self.assertEqual(list_resp.status_code, status.HTTP_200_OK)
        self.assertEqual(len(list_resp.data), 2)

        search_resp = self.client.get("/api/departments/?search=Human")
        self.assertEqual(len(search_resp.data), 1)
        self.assertEqual(search_resp.data[0]["name"], "Human Resources")

        blank_resp = self.client.post("/api/departments/", {"name": "   "}, format="json")
        self.assertEqual(blank_resp.status_code, status.HTTP_400_BAD_REQUEST)

        create_resp = self.client.post("/api/departments/", {"name": "  Operations  "}, format="json")
        self.assertEqual(create_resp.status_code, status.HTTP_201_CREATED)
        self.assertEqual(create_resp.data["name"], "Operations")
        dept_id = create_resp.data["id"]

        patch_resp = self.client.patch(
            f"/api/departments/{dept_id}/",
            {"name": "Ops"},
            format="json",
        )
        self.assertEqual(patch_resp.status_code, status.HTTP_200_OK)
        self.assertEqual(patch_resp.data["name"], "Ops")

        del_resp = self.client.delete(f"/api/departments/{dept_id}/")
        self.assertEqual(del_resp.status_code, status.HTTP_204_NO_CONTENT)
        self.assertFalse(Department.objects.filter(id=dept_id).exists())

    def test_employee_crud_filtering_and_validation(self):
        create_resp = self.client.post(
            "/api/employees/",
            {
                "name": "Rohan Verma",
                "email": "rohan@example.com",
                "department": self.hr.id,
                "salary": "64000.00",
            },
            format="json",
        )
        self.assertEqual(create_resp.status_code, status.HTTP_201_CREATED)
        self.assertEqual(create_resp.data["department_name"], "Human Resources")
        emp_id = create_resp.data["id"]

        # Filtering by department and search
        dept_filter = self.client.get(f"/api/employees/?department={self.hr.id}")
        self.assertEqual(len(dept_filter.data), 1)
        self.assertEqual(dept_filter.data[0]["email"], "rohan@example.com")

        search_resp = self.client.get("/api/employees/?search=priya")
        self.assertEqual(len(search_resp.data), 1)
        self.assertEqual(search_resp.data[0]["id"], self.employee.id)

        # Validation failures
        neg_salary = self.client.post(
            "/api/employees/",
            {
                "name": "Bad Salary",
                "email": "bad@example.com",
                "department": self.eng.id,
                "salary": "-50.00",
            },
            format="json",
        )
        self.assertEqual(neg_salary.status_code, status.HTTP_400_BAD_REQUEST)

        dup_email = self.client.post(
            "/api/employees/",
            {
                "name": "Duplicate",
                "email": "priya@example.com",
                "department": self.eng.id,
                "salary": "50000.00",
            },
            format="json",
        )
        self.assertEqual(dup_email.status_code, status.HTTP_400_BAD_REQUEST)

        # Update & delete
        update_resp = self.client.patch(
            f"/api/employees/{emp_id}/",
            {"salary": "70000.00"},
            format="json",
        )
        self.assertEqual(update_resp.status_code, status.HTTP_200_OK)
        self.assertEqual(update_resp.data["salary"], "70000.00")

        del_resp = self.client.delete(f"/api/employees/{emp_id}/")
        self.assertEqual(del_resp.status_code, status.HTTP_204_NO_CONTENT)
        self.assertFalse(Employee.objects.filter(id=emp_id).exists())


class WebViewTests(TestCase):
    """Tests for HTML template views for employees and departments."""

    def test_empty_state_then_full_crud_flow(self):
        # Empty state guides creating a department first
        empty_resp = self.client.get(reverse("employee-list"))
        self.assertEqual(empty_resp.status_code, 200)
        self.assertContains(empty_resp, "Start by adding a department")

        # Employee create form warns when no departments exist yet
        no_dept_form = self.client.get(reverse("employee-create"))
        self.assertEqual(no_dept_form.status_code, 200)
        self.assertContains(no_dept_form, "create a department")

        # Department list empty state
        dept_list_empty = self.client.get(reverse("department-list"))
        self.assertEqual(dept_list_empty.status_code, 200)
        self.assertContains(dept_list_empty, "No departments yet")

        # Create department via web form
        dept_create = self.client.post(
            reverse("department-create"),
            {"name": "Product"},
            follow=True,
        )
        self.assertEqual(dept_create.status_code, 200)
        self.assertContains(dept_create, "Product")
        dept = Department.objects.get(name="Product")

        # Blank department rejected
        invalid_dept = self.client.post(reverse("department-create"), {"name": "   "})
        self.assertEqual(invalid_dept.status_code, 200)
        self.assertContains(invalid_dept, "This field is required.")

        # Create employee via web form
        emp_create = self.client.post(
            reverse("employee-create"),
            {
                "name": "Kavya Joshi",
                "email": "kavya@example.com",
                "department": dept.id,
                "salary": "78000.00",
            },
            follow=True,
        )
        self.assertEqual(emp_create.status_code, 200)
        self.assertContains(emp_create, "Kavya Joshi")
        self.assertContains(emp_create, "$78000.00")
        emp = Employee.objects.get(email="kavya@example.com")

        # Negative salary rejected in web form
        bad_emp = self.client.post(
            reverse("employee-create"),
            {
                "name": "Neg Emp",
                "email": "neg@example.com",
                "department": dept.id,
                "salary": "-10.00",
            },
        )
        self.assertEqual(bad_emp.status_code, 200)
        self.assertContains(bad_emp, "Salary cannot be negative.")

        # Search and department filter
        filtered = self.client.get(reverse("employee-list"), {"q": "Kavya", "department": dept.id})
        self.assertEqual(filtered.status_code, 200)
        self.assertContains(filtered, "Kavya Joshi")

        no_match = self.client.get(reverse("employee-list"), {"q": "NonExistent"})
        self.assertEqual(no_match.status_code, 200)
        self.assertContains(no_match, "No matching employees found")

        # Update employee
        emp_update = self.client.post(
            reverse("employee-update", args=[emp.pk]),
            {
                "name": "Kavya Joshi",
                "email": "kavya@example.com",
                "department": dept.id,
                "salary": "82000.00",
            },
            follow=True,
        )
        self.assertEqual(emp_update.status_code, 200)
        self.assertContains(emp_update, "$82000.00")

        # Department delete confirmation warns about cascade
        dept_del_get = self.client.get(reverse("department-delete", args=[dept.pk]))
        self.assertEqual(dept_del_get.status_code, 200)
        self.assertContains(dept_del_get, "1")

        # Employee delete confirmation page
        emp_del_get = self.client.get(reverse("employee-delete", args=[emp.pk]))
        self.assertEqual(emp_del_get.status_code, 200)
        self.assertContains(emp_del_get, "kavya@example.com")

        # Delete employee
        emp_del_post = self.client.post(reverse("employee-delete", args=[emp.pk]), follow=True)
        self.assertEqual(emp_del_post.status_code, 200)
        self.assertFalse(Employee.objects.filter(pk=emp.pk).exists())

        # Rename and delete department
        dept_update = self.client.post(
            reverse("department-update", args=[dept.pk]),
            {"name": "Product Design"},
            follow=True,
        )
        self.assertEqual(dept_update.status_code, 200)
        self.assertContains(dept_update, "Product Design")

        dept_del_post = self.client.post(reverse("department-delete", args=[dept.pk]), follow=True)
        self.assertEqual(dept_del_post.status_code, 200)
        self.assertFalse(Department.objects.filter(pk=dept.pk).exists())
