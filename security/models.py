# users/models.py
from django.contrib.auth.models import AbstractUser
from django.db import models

class Role(models.Model):
    name = models.CharField(max_length=50, unique=True)  # 'USER', 'ADMIN', ...
    description = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.name

class User(AbstractUser):
    email = models.EmailField(unique=True)
    # is_verified = models.BooleanField(default=False)

    role = models.ForeignKey(Role, on_delete=models.SET_DEFAULT, default=1)  # FK tới Role

    def __str__(self):
        return self.username
