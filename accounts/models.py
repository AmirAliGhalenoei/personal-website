from django.db import models
from django.contrib.auth.models import AbstractUser

from .managers import UserManager

class User(AbstractUser):
    username = models.CharField(max_length=80, unique=True, db_index=True)
    email = models.EmailField(max_length=80, unique=True, null=True, blank=True)

    first_name = None
    last_name = None

    USERNAME_FIELD = "username"
    REQUIRED_FIELDS = []

    objects = UserManager()

    def __str__(self):
        return self.username


