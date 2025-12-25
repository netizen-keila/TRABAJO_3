from django.db import models
from django.contrib.auth.models import User

class Preference(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="preferences")
    spotify_id = models.CharField(max_length=100)
    name = models.CharField(max_length=255)
    item_type = models.CharField(max_length=50) # 'track' o 'artist'

    def __str__(self):
        return f"{self.name} ({self.user.username})"

