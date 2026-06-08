from django.db import models
from django.contrib.auth.models import User

# Create your models here.

class user_table(models.Model):
    name=models.TextField()
    place=models.TextField()
    pin=models.IntegerField()
    phone=models.BigIntegerField()
    email=models.TextField()
    image=models.FileField()
    gender=models.TextField()
    login=models.ForeignKey(User,on_delete=models.CASCADE)
    
    
class category_table(models.Model):
    category=models.TextField()
    
class product_table(models.Model):
    product_name=models.TextField()
    product_img=models.FileField()
    price=models.IntegerField()
    category=models.ForeignKey(category_table,on_delete=models.CASCADE)
    quantity=models.IntegerField()
        
        
        
        
class complaint_table(models.Model):    
    user=models.ForeignKey(user_table,on_delete=models.CASCADE)
    complaint=models.TextField()
    data=models.DateField()
    reply=models.TextField()
  