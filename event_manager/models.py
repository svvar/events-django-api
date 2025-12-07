from django.db import models
from django.contrib.auth.models import User


class Event(models.Model):
    title = models.TextField(null=False, unique=True)
    description = models.TextField(null=False)
    date = models.DateTimeField(null=False)
    location = models.TextField(null=False)
    organizer = models.TextField(null=False)
    created_at = models.DateTimeField(auto_now_add=True)

class EventRegistration(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    event = models.ForeignKey(Event, on_delete=models.CASCADE)
    registered_at = models.DateTimeField(auto_now_add=True)

