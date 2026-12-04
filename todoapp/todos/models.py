from django.conf import settings
from django.db import models

class User(models.Model):
    id = models.IntegerField(primary_key=True)
    username = models.CharField(max_length=300)
    password = models.CharField(max_length=100)

    def __str__(self):
        return self.username

class Note(models.Model):
    id = models.IntegerField(primary_key=True)
    note = models.CharField(max_length=200)
    created_at = models.DateTimeField("creation time")
    # Fix for flaw 2 (A02_2021-Cryptographic_Failures)
    # owner = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="notes")
    #
    # !!! Also comment next line for the flaw 2 fix
    owner = models.ForeignKey(User, on_delete=models.CASCADE, related_name="notes")
    
    def __str__(self):
        return self.note