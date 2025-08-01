from django.contrib.auth.models import AbstractUser
from django.db import models

# Create your models here.
class CustomUser(AbstractUser):
    ROLE_CHOICES = [
        ('admin','Admin'), # first value we store in DB,
        ('sales','Sales')   # second value we show in the form
    ]
    role = models.CharField(max_length = 10,choices = ROLE_CHOICES, default = 'sales')

# Create your models here.
class Student(models.Model):
    added_by = models.ForeignKey(CustomUser,blank=True, null=True, on_delete = models.SET_NULL)
    name = models.CharField(max_length=100)
    email = models.EmailField(max_length=100, unique=True)
    age = models.IntegerField()
    place = models.CharField(max_length=80)
    gender = models.CharField(max_length=30)
    skillset = models.CharField(max_length=255)
    state = models.CharField(max_length=50)

    def __str__(self):    
        return self.name