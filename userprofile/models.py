from django.db import models
from django.contrib.auth.models import User
from django.db.models.signals import post_save
from django.dispatch import receiver

# Create your models here.
class UserProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='userprofile')
    hash = models.CharField(max_length=64)
    sqid = models.CharField(max_length=20, default='')

    # Flags
    email_verified = models.BooleanField(default=False)
    receive_updates = models.BooleanField(default=True)

    def __str__(self):
        return self.user.username + ' profile'