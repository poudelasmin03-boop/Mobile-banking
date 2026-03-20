from django.db import models
from django.contrib.auth.models import User
import random

# Create your models here.
def account_nbr():
  return random.randint(1000000000,9999999999)


class Bank(models.Model):
  user=models.OneToOneField(User,on_delete=models.CASCADE)
  account_nbr=models.CharField(default=account_nbr,unique=True,editable=False)
  balance=models.FloatField(default=00)
  
  def __str__(self):
    return self.user.username
  
  
class Transcation(models.Model):
  user=models.ForeignKey(User,on_delete=models.CASCADE)
  amount=models.DecimalField(max_digits=12,decimal_places=2,default=0)
  type=models.CharField(max_length=100,default='deposit')
  created_at=models.DateTimeField(auto_now_add=True)
  
  #Note in date  H means 24 hrs and h means 12 hrs and title in  table means deposite->Deposite like this
  def __str__(self):
    return self.user.username
  
    