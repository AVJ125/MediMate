from django.db import models
from django.contrib.auth.models import User


class Doctor(models.Model):
    user=models.OneToOneField(User,on_delete=models.CASCADE)
    speciality=models.CharField(max_length=100)
    

    def __str__(self):
        return f"Dr. {self.user.username} - {self.speciality}"
    
class Patient(models.Model):
    user=models.OneToOneField(User,on_delete=models.CASCADE)
    doctors=models.ManyToManyField(Doctor,related_name="patients")

    def __str__(self):
        return self.user.username
# Create your models here.
