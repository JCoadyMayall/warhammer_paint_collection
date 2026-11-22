from django.db import models


class SearchPaints(models.Model):
    name = models.CharField(max_length=50)
    description = models.TextField()

    def __str__(self):
        return self.name

class UserPaint(models.Model):
    id = models.CharField(max_length=50, primary_key=True)
    name = models.CharField(max_length=50)
    brand = models.CharField(max_length=50)
    range = models.CharField(max_length=50)
    type = models.CharField(max_length=50)
    hex = models.CharField(max_length=50)
    code = models.CharField(max_length=50, null=True)
    discontinued = models.BooleanField()
    metallic = models.BooleanField(default=False)

    def __str__(self):
        return self.name
