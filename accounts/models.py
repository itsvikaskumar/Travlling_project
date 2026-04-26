from django.db import models

class Payment(models.Model):
    PAYMENT_METHODS = [
        ('UPI', 'UPI'),
        ('CARD', 'Credit/Debit Card'),
        ('CASH', 'Cash on Arrival'),
    ]

    name = models.CharField(max_length=100)
    method = models.CharField(max_length=20, choices=PAYMENT_METHODS)
    details = models.CharField(max_length=200)
    amount = models.IntegerField(default=5000)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name