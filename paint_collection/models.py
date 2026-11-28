from django.contrib.auth.models import User
from django.db import models


class Paint(models.Model):
    user = models.ForeignKey(User, default=1, on_delete=models.CASCADE)
    id = models.CharField(max_length=50, primary_key=True, unique=True)
    name = models.CharField(max_length=50)
    brand = models.CharField(max_length=50)
    range = models.CharField(max_length=50)
    type = models.CharField(max_length=50)
    hex = models.CharField(max_length=50)
    code = models.CharField(max_length=50, blank=True, null=True)
    discontinued = models.BooleanField(default=False)
    metallic = models.BooleanField(default=False, blank=True, null=True)

    def __str__(self):
        return self.name
