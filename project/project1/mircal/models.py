from django.db import models

# Create your models here.

class Miracl(models.Model):
    name=models.CharField(max_length=100)
    sub1=models.IntegerField(default=0)
    sub2=models.IntegerField(default=0)
    sub3=models.IntegerField(default=0)
    sub4=models.IntegerField(default=0)
    sub5=models.IntegerField(default=0)