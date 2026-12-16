from django.db import models


class Book(models.Model):
    name = models.CharField(max_length=100)
    author = models.CharField(max_length=100)
    publisher = models.CharField(max_length=100)
    publishing_yr = models.IntegerField()
    price = models.IntegerField()
    
    
    def __str__(self):
        return self.name