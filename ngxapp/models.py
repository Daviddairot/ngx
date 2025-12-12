from django.db import models
from django.contrib.auth.models import AbstractUser

class CustomUser(AbstractUser):
    bio = models.TextField(blank=True, null=True)
    location = models.CharField(max_length=100, blank=True, null=True)
    age = models.PositiveIntegerField(blank=True, null=True)
    balance = models.DecimalField(max_digits=10, decimal_places=2, default=1500000.00)

    def __str__(self):
        return self.username