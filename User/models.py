from django.db import models
from Guest.models import *
from Seller.models import *
# Create your models here.

class tbl_complaint(models.Model):
    complaint_title=models.CharField(max_length=30)
    complaint_content=models.CharField(max_length=30)
    complaint_reply=models.CharField(max_length=30)
    complaint_status=models.IntegerField(default=0)
    complaint_sellerid=models.ForeignKey(tbl_seller,on_delete=models.CASCADE,null=True)
    complaint_userid=models.ForeignKey(tbl_user,on_delete=models.CASCADE,null=True)



class tbl_booking(models.Model):
    booking_date = models.DateField(auto_now_add=True)
    booking_amount = models.CharField(max_length=30)
    booking_status = models.IntegerField(default=0)
    user = models.ForeignKey(tbl_user, on_delete=models.CASCADE)

class tbl_cart(models.Model):
    cart_qty = models.IntegerField(default=1)
    cart_status = models.IntegerField(default=0)
    plant = models.ForeignKey(tbl_plant, on_delete=models.CASCADE)
    booking = models.ForeignKey(tbl_booking, on_delete=models.CASCADE)

class tbl_rating(models.Model):
    rating_data=models.IntegerField()
    user=models.ForeignKey(tbl_user,on_delete=models.CASCADE)
    user_review=models.CharField(max_length=500)
    plant=models.ForeignKey(tbl_plant,on_delete=models.CASCADE)
    datetime=models.DateTimeField(auto_now_add=True)