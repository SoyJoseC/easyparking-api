from rest_framework import serializers
from .models import Driver, ParkingLotOwner, Entry, Reservation

class DriverSerializer(serializers.ModelSerializer):
    class Meta:
        model = Driver
        fields = ['username', 'email',]

class ParkingLotOwnerSerializer(serializers.ModelSerializer):
    class Meta:
        model = ParkingLotOwner
        fields = ['username', 'email', 'status']

class EntrySerializer(serializers.ModelSerializer):
    class Meta:
        model = Entry
        fields = ['in_time', 'out_time', 'invoice']

class ReservationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Reservation
        fields = ['start_date', 'end_date', 'start_time', 'end_date', 'customer', 'parking_lot']
