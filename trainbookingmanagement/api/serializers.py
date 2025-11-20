from rest_framework import serializers
from booking.models import Passenger


class PassengerSerializers(serializers.ModelSerializer):
    class Meta:
        model = Passenger
        fields = '__all__'