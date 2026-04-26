from django.db import models

class Destination(models.Model):
    name = models.CharField(max_length=100)
    img = models.ImageField(upload_to='pics')
    desc = models.TextField()
    price = models.FloatField(default=1.0)
    offer = models.BooleanField(default=False)

    def __str__(self):
        return self.name