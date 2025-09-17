from django.contrib.auth.models import User
from django.db.models.signals import post_save
from django.dispatch import receiver

from .models import UserProfile

from app.utils import encode_user_id

import hashlib
from sqids import Sqids

@receiver(post_save, sender=User)
def post_user_creation_actions(sender, instance, created, **kwargs):
    """
    Handles the action to be done after a user has been created.
    """
    if created:
        UserProfile.objects.create(
            user=instance,
            hash=hashlib.md5((instance.email + str(instance.date_joined)).encode()).hexdigest(),
            sqid=encode_user_id(instance.id)
        )

