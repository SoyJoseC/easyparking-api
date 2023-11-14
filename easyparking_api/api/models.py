from django.db import models
from django.contrib.auth.models import AbstractBaseUser, AbstractUser

PKL_STATUS = (
    ('f', 'Full'),
    ('a', 'Available'),
    ('c', 'Closed'),
)


# Create your models here.
class CustomUser(AbstractUser):
    ...

class Driver(CustomUser):
    ...

class ParkingLotOwner(CustomUser):
    status = models.CharField(max_length=10, choices=PKL_STATUS, default='c')

class Entry(models.Model):
    in_time = models.TimeField(auto_now_add=True)
    out_time = models.TimeField()
    invoice = models.FloatField()

class Reservation(models.Model):
    start_date = models.DateField()
    end_date = models.DateField()
    start_time = models.TimeField()
    end_time = models.TimeField()

    customer = models.ForeignKey(Driver, on_delete= models.CASCADE)
    parking_lot = models.ForeignKey(ParkingLotOwner, on_delete= models.CASCADE)