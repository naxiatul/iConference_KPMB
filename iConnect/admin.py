from django.contrib import admin
from .models import IConference, Organizer, Room, Booking

# Register your models here.
admin.site.register(IConference)
admin.site.register(Organizer)
admin.site.register(Room)