from django.db import models
from django.contrib.auth.models import AbstractUser

# Create your models here.
class Login(AbstractUser):
    usertype = models.CharField(max_length=40, null=True)
    viewpassword = models.CharField(max_length=40, null=True)


class Registration(models.Model):
    name = models.CharField(max_length=30, null=True)
    image = models.ImageField(upload_to='uploadimage', null=True)
    Address = models.CharField(max_length=100, null=True)
    Email = models.CharField(max_length=50, null=True)
    phone = models.CharField(max_length=30, null=True)
    user = models.ForeignKey('Login', on_delete=models.CASCADE, null=True)


class Movie(models.Model):
    name=models.CharField(max_length=50,null=True)
    image=models.ImageField(upload_to='uploadimage',null=True)
    genre=models.CharField(max_length=20,default="Action")
    review=models.CharField(max_length=500,null=True)
    writer=models.CharField(max_length=100,null=True)
    director=models.CharField(max_length=40,null=True)
    stars=models.CharField(max_length=100,null=True)
    release=models.CharField(max_length=40,null=True)
    reviews_count = models.IntegerField(default=0,null=True)
    average_rating=models.IntegerField(default=0,null=True)

class add_review(models.Model):
    movie=models.ForeignKey(Movie,on_delete=models.CASCADE,null=True)
    user=models.ForeignKey(Registration,on_delete=models.CASCADE,null=True)
    review=models.CharField(max_length=300,null=True)
    title=models.CharField(max_length=300,null=True)
    rating = models.IntegerField(null=True)
    date=models.DateTimeField(auto_now_add=True,null=True)

                            

