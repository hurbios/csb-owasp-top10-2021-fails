from django.db import models

class User(models.Model):
    id = models.IntegerField(primary_key=True)
    username = models.CharField(max_length=300)
    password = models.CharField(max_length=100)

    def __str__(self):
        return self.action

class Note(models.Model):
    id = models.IntegerField(primary_key=True)
    note = models.CharField(max_length=200)
    created_at = models.DateTimeField("creation time")
    owner = models.ForeignKey(User, on_delete=models.CASCADE, related_name="notes")
    
    def __str__(self):
        return self.note