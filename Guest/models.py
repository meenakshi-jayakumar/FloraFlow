from django.db import models
from Admin.models import *
# Create your models here.

class tbl_seller(models.Model):
    seller_name=models.CharField(max_length=30)
    seller_email=models.CharField(max_length=30)
    seller_password=models.CharField(max_length=30)
    seller_address=models.CharField(max_length=30)
    seller_contact=models.CharField(max_length=30)
    seller_placeid=models.ForeignKey(tbl_place,on_delete=models.CASCADE)
    seller_proof=models.FileField(upload_to="Assets/User/")
    seller_photo=models.FileField(upload_to="Assets/User/")
    seller_logo=models.FileField(upload_to="Assets/User/")
    seller_status=models.IntegerField(default=0)

class tbl_user(models.Model):
    user_name=models.CharField(max_length=30)
    user_email=models.CharField(max_length=30)
    user_password=models.CharField(max_length=30)
    user_contact=models.CharField(max_length=30)
    user_address=models.CharField(max_length=30)
    user_placeid=models.ForeignKey(tbl_place,on_delete=models.CASCADE)

