from django.db import models
from django.contrib.auth.models import AbstractUser
from .manager import CustomManager  # match your actual filename


# Create your models here.

class CustomUser(AbstractUser):
    username = None
    phone_number = models.CharField(unique=True, max_length=100)
    age = models.IntegerField(blank=True, null=True)
    gender = models.CharField(choices=(('Male','Male'), ('Female','Female')), max_length=100)
    profile_pic = models.ImageField(upload_to='profile/images/', blank=True)

    USERNAME_FIELD = 'phone_number'
    REQUIRED_FIELDS = []

    objects = CustomManager()

