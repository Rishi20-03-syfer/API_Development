from calendar import TUESDAY
from django.db import models
from django.forms import CharField

# Create your models here.

class Patient(models.Model):
    fname  =  models.CharField(max_length=100,null=True,blank=True)
    lname = models.CharField(max_length=100)
    age = models.IntegerField()
    blood_group = models.CharField(max_length=3,null=True,blank=True)