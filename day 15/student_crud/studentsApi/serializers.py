from rest_framework import serializers
from .models import StudentEntity

class StudentEntitySerializer(serializers.ModelSerializer):
    class Meta:
        model = StudentEntity
        fields = '__all__'
        #firelds that need tp serialize, mention here 