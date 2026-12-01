from django.db import models
from django.contrib.auth.models import User
class Profile(models.Model):
    user = models.OneToOneField(User,on_delete=models.CASCADE)
    phone = models.CharField(max_length=40,blank=True)
    trained = models.BooleanField(default=False)
    blocked_until = models.DateField(null=True,blank=True)
class Tool(models.Model):
    name = models.CharField(max_length=100)
    electric = models.BooleanField(default=False)
    blocked = models.BooleanField(default=False)
    def __str__(self): return self.name
class Reservation(models.Model):
    member = models.ForeignKey(User,on_delete=models.PROTECT)
    tool = models.ForeignKey(Tool,on_delete=models.PROTECT)
    start = models.DateTimeField()
    end = models.DateTimeField()
    status = models.CharField(max_length=12,default='reserved',choices=[(x,x) for x in ['reserved','issued','returned','cancelled']])
    deposit = models.BooleanField(default=False)
    condition = models.CharField(max_length=12,blank=True)
