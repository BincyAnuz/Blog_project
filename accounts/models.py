from django.db import models

# Create your models here.

from django.db import models


class UserProfile(models.Model):
    username = models.CharField(max_length=100,unique=True)
    firstname = models.CharField(max_length=100)
    lastname = models.CharField(max_length=100)
    email = models.EmailField(unique=True,blank=False,null=False)
    profile_pic = models.ImageField(upload_to='profile_pics/')
    contact_number = models.CharField(max_length=15)
    password = models.CharField(max_length=50)
    password2 = models.CharField(max_length=50)


    def __str__(self):
        return '{}'.format(self.username)


class LoginTable(models.Model):
    username = models.CharField(max_length=100, unique=True)
    firstname = models.CharField(max_length=100)
    lastname = models.CharField(max_length=100)
    email = models.EmailField(unique=True, blank=False, null=False)
    profile_pic = models.ImageField(upload_to='profile_pics/')
    contact_number = models.CharField(max_length=15)
    password = models.CharField(max_length=50)
    password2 = models.CharField(max_length=50)
    type = models.CharField(max_length=20)
    is_blocked = models.BooleanField(default=False)

    def __str__(self):
        return '{}'.format(self.username)