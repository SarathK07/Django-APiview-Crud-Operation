from django.contrib import admin
from . models import Passenger

# Register your models here.
class PassengerAdmin(admin.ModelAdmin):
    list_display = ['passenger_name','seat_number','boarding_point','destination']


admin.site.register(Passenger,PassengerAdmin)