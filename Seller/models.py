from django.db import models
from Admin.models import *
from Guest.models import *
# Create your models here.

class tbl_plant(models.Model):
    plant_name=models.CharField(max_length=30)
    plant_details=models.CharField(max_length=30)
    plant_subcategoryid=models.ForeignKey(tbl_subcategory,on_delete=models.CASCADE)
    plant_sellerid=models.ForeignKey(tbl_seller,on_delete=models.CASCADE)
    plant_price=models.CharField(max_length=30)

class tbl_stock(models.Model):
    stock_count=models.CharField(max_length=30)
    stock_plantid=models.ForeignKey(tbl_plant,on_delete=models.CASCADE)

class tbl_gallery(models.Model):
    gallery_file=models.FileField(upload_to="Assets/Plant")
    plantid=models.ForeignKey(tbl_plant,on_delete=models.CASCADE)
