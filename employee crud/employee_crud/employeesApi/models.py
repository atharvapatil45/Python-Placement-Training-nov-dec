from django.db import models 

class Department(models.Model):    
    dept_name = models.CharField(max_length=100, unique=True)    
    
    def __str__(self):        
        return self.dept_name 
    
    class Employee(models.Model):    
        emp_name = models.CharField(max_length=120)    
        emp_salary = models.DecimalField(max_digits=12, decimal_places=2)    
        emp_experience = models.PositiveIntegerField()    
        department = models.ForeignKey(
            Department,
            on_delete=models.CASCADE,
            related_name='employees',
                    )    
        
        def __str__(self):        
            return self.emp_name