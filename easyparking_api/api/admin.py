from django.contrib import admin
from .models import Reservation, Entry, Driver, ParkingLotOwner


# Register your models here.
admin.site.register(Reservation)
admin.site.register(Entry)
admin.site.register(Driver)
admin.site.register(ParkingLotOwner)