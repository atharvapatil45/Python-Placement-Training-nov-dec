from django.shortcuts import render

# Create your views here.
from rest_framework import viewsets
from .models import StudentEntity
from .serializers import StudentEntitySerializer

class StudentViewSet(viewsets.ModelViewSet):

    queryset = StudentEntity.objects.all()
    serializer_class = StudentEntitySerializer