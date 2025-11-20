from django.db import models

# Create your models here.
class Passenger(models.Model):
    passenger_name = models.CharField(max_length=255)
    seat_number = models.IntegerField()
    boarding_point = models.CharField(max_length=255)
    destination = models.CharField(max_length=255)


    def __str__(self):
        return self.passenger_name