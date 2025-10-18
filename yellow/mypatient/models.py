from django.db import models
from django.utils import timezone

# Create your models here.

class Patient(models.Model):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    date_of_birth = models.DateField()
    gender = models.CharField(
        max_length = 10,
        choices = [('Male','Male'),('Female','Female'),('Other','Other')]
    )
    address = models.TextField(blank=True,null=True)
    medical_history = models.TextField(blank=True,null=True)
    phone = models.CharField(max_length=20,blank=True,null=True)
    date_registered = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.first_name}{self.last_name}"

