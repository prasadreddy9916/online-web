from django.db.models.signals import post_save
from django.dispatch import receiver
from django.conf import settings
from .models import Profile

User = settings.AUTH_USER_MODEL


@receiver(post_save,sender=User)
def create_user_profile(sender,instance,created,**kwargs):
    
    if created:
        full_name = f'{instance.first_name}{instance.last_name}'.strip()
        
        Profile.objects.create(
            user=instance,
            username=instance.username,
            email=instance.email,
            full_name=full_name
        )
        