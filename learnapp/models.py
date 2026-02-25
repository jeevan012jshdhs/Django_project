from django.db import models
from django.contrib.auth.models import User

# Create your models here.
user_type_choices    = [
    ("USER","user"),
    ("VENDOR","vendor")
]

class UserDetails(models.Model):
    user = models.OneToOneField(User,on_delete=models.CASCADE)
   
    # Additional fields
    phone = models.BigIntegerField()
    address = models.CharField(max_length=100)
    street = models.CharField(max_length=100)
    city = models.CharField(max_length=100)
    zipcode = models.IntegerField()
    userpic = models.ImageField(upload_to='userimg/',blank=True,null=True)

    user_type = models.CharField(max_length=10, choices=user_type_choices,default="USER")


    def __str__(self):
        return self.user.username





