from django.db import models

# Create your models here.
from django.db import models

class Booking(models.Model):
    name = models.CharField(max_length=100)
    destination = models.CharField(max_length=100)
    date = models.DateField()
    persons = models.IntegerField()
    phone = models.CharField(max_length=15)

    def __str__(self):
        return self.name