from django.db import models
from django.contrib.auth.models import AbstractUser

class User(AbstractUser):
    ROLE_CHOICES =(('admin', 'Admin'),
                   ('user', 'User'),
                   ('superuser', 'Superuser')
                   )
    
    role = models.CharField(max_length=20,choices=ROLE_CHOICES,default='user')
    
    email = models.EmailField(unique=True)
    
    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['username']
    
    def __str__(self):
        return self.email 
    
    
