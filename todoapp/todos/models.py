from django.db import models


class Note(models.Model):
    note = models.CharField(max_length=200)
    created_at = models.DateTimeField("creation time")
    
    def __str__(self):
        return self.note

class User(models.Model):
    id = models.IntegerField(primary_key=True)
    username = models.CharField(max_length=300)
    password = models.CharField(max_length=100)
    # note = models.ForeignKey(Note, on_delete=models.CASCADE)

    def __str__(self):
        return self.action
