from django.db import models

class Department(models.Model):
    dept_name = models.CharField(max_length=100)

    def __str__(self):
        return self.dept_name


class Employee(models.Model):
    emp_name = models.CharField(max_length=100)
    emp_salary = models.DecimalField(max_digits=10, decimal_places=2)
    emp_experience = models.IntegerField(help_text="Experience in years")
    department = models.ForeignKey(
        Department,
        on_delete=models.CASCADE,
        related_name='employees'
    )

    def __str__(self):
        return f"{self.emp_name} ({self.department.dept_name})"