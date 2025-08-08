from django.db import models
from django.contrib.auth.models import AbstractUser

# Create your models here.
class User(AbstractUser):
    name=models.CharField()
    phone=models.CharField(max_length=11)
    
    
    
    is_active=models.BooleanField(default=False)
    otp=models.CharField(max_length=4, null=True, blank=True)

    # class meta:
    #     table_name = "User"