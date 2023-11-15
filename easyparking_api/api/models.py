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
    profile_image = models.ImageField(upload_to='profile_images', blank=True, null= True)
    full_name = models.CharField(max_length=250)
    driver_id = models.ImageField()
    driver_id_number = models.IntegerField()
    license_plate = models.ImageField()
    license_plate_number = models.IntegerField()

class ParkingLotOwner(CustomUser):
    profile_image =  models.ImageField(upload_to='profile_images', blank=True, null=True)
    status = models.CharField(max_length=10, choices=PKL_STATUS, default='c')
    spaces_available = models.IntegerField(blank=True, null=True)
    hourly_rate = models.FloatField(blank=True, null=True)
    daily_rate = models.FloatField(blank=True, null=True)
    monthly_rate = models.FloatField(blank=True, null=True)

class Entry(models.Model):
    customer = models.ForeignKey(Driver, on_delete=models.CASCADE)
    parking_lot = models.ForeignKey(ParkingLotOwner, on_delete=models.CASCADE)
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