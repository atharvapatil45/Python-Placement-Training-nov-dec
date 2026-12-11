from django.db import models


# Create your models here.
class memebers(models.Model):
    firstname=models.CharField(max_length=255)
    lastname=models.CharField(max_length=255)

# Create your models here.
