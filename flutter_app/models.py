from django.contrib.auth.models import AbstractUser
from django.db import models

class CustomUser(AbstractUser):
    first_name = models.CharField(max_length=100)
    second_name = models.CharField(max_length=100, blank=True, null=True)
    sir_name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=15)
    dob = models.DateField()
    street = models.CharField(max_length=100)
    house_number = models.CharField(max_length=20)

    REQUIRED_FIELDS = [
        'email', 'first_name', 'second_name', 'sir_name',
        'phone', 'dob', 'street', 'house_number'
    ]

    def __str__(self):
        return self.username
