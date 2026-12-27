from django.db import models

# Create your models here.
class Booking(models.Model):
    name = models.CharField(max_length=100)
    phone = models.CharField(max_length=15)
    service = models.CharField(max_length=100)
    date_time = models.DateTimeField()