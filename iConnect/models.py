from django.db import models

# Create your models here.
class IConference(models.Model):
    iConference_id = models.CharField(max_length=20, primary_key=True)
    iConference_name = models.TextField(max_length=50)
    date = models.DateField()
    time = models.TimeField()
    organizer = models.ForeignKey('Organizer', on_delete=models.CASCADE)
    room = models.ForeignKey('Room', on_delete=models.CASCADE)

class Organizer(models.Model):
    organizer_id = models.CharField(max_length=20, primary_key=True)
    organizer_name = models.TextField(max_length=50)
    organizer_email = models.TextField(max_length=50)
    organizer_nophone = models.CharField(max_length=15)
    organizer_address = models.TextField(max_length=50)

class Room(models.Model):
    room_id = models.CharField(max_length=10, primary_key=True)
    room_name = models.TextField(max_length=20)
    building = models.TextField(max_length=20)
    capacity = models.PositiveIntegerField()

class Participant(models.Model):
    participant_id = models.CharField(max_length=20, primary_key=True)
    participant_name = models.TextField(max_length=50)
    participant_email = models.TextField(max_length=50)
    participant_nophone = models.CharField(max_length=15)

class Speaker(models.Model):
    speaker_id = models.CharField(max_length=20, primary_key=True)
    speaker_name = models.TextField(max_length=50)
    speaker_email = models.TextField(max_length=50)
    speaker_address = models.TextField(max_length=50)
    speaker_nophone = models.CharField(max_length=15)

class Speaker_Conference(models.Model):
    speaker = models.ForeignKey('Speaker', on_delete=models.CASCADE)
    iConference = models.ForeignKey('IConference', on_delete=models.CASCADE)

class Booking(models.Model):
    booking_date = models.DateField()
    participant = models.ForeignKey('Participant', on_delete=models.CASCADE)
    iconference = models.ForeignKey('IConference', on_delete=models.CASCADE)
     