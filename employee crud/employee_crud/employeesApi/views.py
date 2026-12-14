from django.shortcuts import render
from rest_framework import viewsets 
from .models import Department, Employee 
from .serializers import DepartmentSerializer, EmployeeSerializer 

class DepartmentViewSet(viewsets.ModelViewSet):    
    queryset = Department.objects.all()    
    serializer_class = DepartmentSerializer 
    
    class EmployeeViewSet(viewsets.ModelViewSet):    
        queryset = Employee.objects.select_related('department').all()   
        serializer_class = EmployeeSerializer
