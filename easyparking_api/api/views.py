from django.shortcuts import render
from rest_framework import viewsets, permissions
from rest_framework.authentication import BasicAuthentication

# Create your views here.
from .serializers import DriverSerializer, ParkingLotOwnerSerializer, EntrySerializer, ReservationSerializer
from .models import Driver, ParkingLotOwner, Entry, Reservation

class DriverViewSet(viewsets.ModelViewSet):
    queryset = Driver.objects.all()
    serializer_class = DriverSerializer

class ParkingLotOwnerViewSet(viewsets.ModelViewSet):
    queryset = ParkingLotOwner.objects.all()
    serializer_class = ParkingLotOwnerSerializer

class EntryViewSet(viewsets.ModelViewSet):
    queryset = Entry.objects.all()
    serializer_class = EntrySerializer
    
class ReservationViewSet(viewsets.ModelViewSet):
    queryset = Reservation.objects.all()
    serializer_class = ReservationSerializer


