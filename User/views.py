from django.shortcuts import render,redirect
from Guest.models import *
from Seller.models import *
from User.models import *
from django.db.models import Sum
from django.http import JsonResponse

import pandas as pd
from Guest.models import *
from Admin.models import *
from django.http import JsonResponse
from datetime import date

from django.core.files.storage import FileSystemStorage
from tensorflow.keras.utils import load_img
from keras_preprocessing.image import img_to_array
from keras.models import load_model
import numpy as np


from django.shortcuts import render
from django.core.files.storage import FileSystemStorage
from tensorflow.keras.models import load_model
import cv2
import numpy as np
import os
import random
from django.conf import settings
from django.core.mail import send_mail
# Create your views here.
def homepage(request):
    if "uid" in request.session:
        return render(request,'User/HomePage.html')
    else:
        redirect("Guest:login")

def myprofile(request):
    if "uid" in request.session:
        user=tbl_user.objects.get(id=request.session['uid'])
        return render(request,'User/MyProfile.html',{"user":user})
    else:
        redirect("Guest:login")
        
def editprofile(request):
    if "uid" in request.session:
        user=tbl_user.objects.get(id=request.session['uid'])
        if request.method == "POST":
            user.user_name=request.POST.get("txtepname")
            user.user_email=request.POST.get("txtepe")
            user.user_address=request.POST.get("txtepa")
            user.user_contact=request.POST.get("txtepc")
            user.save()
            return render(request,"User/EditProfile.html",{'msg':"Profile Updated"})
        else:
            return render(request,'User/EditProfile.html',{"user":user})
    else:
        redirect("Guest:login")

def changepassword(request):
    if "uid" in request.session:
        user=tbl_user.objects.get(id=request.session['uid'])
        if request.method == "POST":
            currentpass=request.POST.get("txtcp")
            newpass=request.POST.get("txtnp")
            confirmpass=request.POST.get("txtcpp")
            if user.user_password == currentpass:
                if newpass == confirmpass:
                    user.user_password=confirmpass
                    user.save()
                    return render(request,"User/MyProfile.html",{"msg":"Password Updated..."})
                else:
                    return render(request,"User/ChangePassword.html",{"msg":"Confirm password error"})
            else:
                return render(request,"User/ChangePassword.html",{"msg":"Current password error"})
        else:
            return render(request,'User/ChangePassword.html')
    else:
        redirect("Guest:login")

def complaint(request):
    if "uid" in request.session:
        user=tbl_user.objects.get(id=request.session['uid'])
        com=tbl_complaint.objects.filter(complaint_userid=user)
        if request.method=="POST":
            tbl_complaint.objects.create(complaint_title=request.POST.get("txttit"),complaint_content=request.POST.get("txtcont"),complaint_userid=user)
            return redirect("User:complaint")
        return render(request,'User/Complaint.html',{'com':com})
    else:
        redirect("Guest:login")

def diseasedetection(request):
    if "uid" in request.session:
        return render(request,'User/DiseaseDetection.html')
    else:
        redirect("Guest:login")
        
def ViewSeller(request):
    if "uid" in request.session:
        seller=tbl_seller.objects.filter(seller_status=1)
        return render(request,'User/ViewSeller.html',{'seller':seller})
    else:
        redirect("Guest:login")

def ViewPlant(request,id):
    ar=[1,2,3,4,5]
    parry=[]
    avg=0
    plant=tbl_plant.objects.filter(plant_sellerid=id)
    for i in plant:
        tot=0
        ratecount=tbl_rating.objects.filter(plant=i.id).count()
        if ratecount>0:
            ratedata=tbl_rating.objects.filter(plant=i.id)
            for j in ratedata:
                tot=tot+j.rating_data
                avg=tot//ratecount
                #print(avg)
            parry.append(avg)
        else:
            parry.append(0)
            # print(parry)
    datas=zip(plant,parry)
    return render(request,'User/ViewPlant.html',{'plant':datas,"sid":id,"ar":ar})

def MyBooking(request):
    if "uid" in request.session:
        book=tbl_booking.objects.filter(user=request.session["uid"])
        return render(request,'User/MyBooking.html',{'booking':book})
    else:
        redirect("Guest:login")

def MyPlant(request,id):
    cart = tbl_cart.objects.filter(booking_id=id).select_related('plant')
    return render(request,'User/MyPlant.html',{'cart':cart})

def Addcart(request,pid,sid):
    plantdata=tbl_plant.objects.get(id=pid)
    user=tbl_user.objects.get(id=request.session["uid"])
    bookingcount=tbl_booking.objects.filter(user=user,booking_status=0).count()
    if bookingcount>0:
        bookingdata=tbl_booking.objects.get(user=user,booking_status=0)
        cartcount=tbl_cart.objects.filter(booking=bookingdata,plant=plantdata).count()
        if cartcount>0:
            msg="Already added"
            return render(request,"User/ViewPlant.html",{'msg':msg,'sid':sid})
        else:
            tbl_cart.objects.create(booking=bookingdata,plant=plantdata)
            msg="Added To cart"
            return render(request,"User/ViewPlant.html",{'msg':msg,'sid':sid})
    else:
        bookingdata = tbl_booking.objects.create(user=user)
        tbl_cart.objects.create(booking=tbl_booking.objects.get(id=bookingdata.id),plant=plantdata)
        msg="Added To cart"
        return render(request,"User/ViewPlant.html",{'msg':msg,"sid":sid})

def Mycart(request):   
    if "uid" in request.session:
        if request.method=="POST":
            bookingdata=tbl_booking.objects.get(id=request.session["bookingid"])
            bookingdata.booking_amount=request.POST.get("carttotalamt")
            bookingdata.booking_status=1
            bookingdata.save()
            cart = tbl_cart.objects.filter(booking=bookingdata)
            for i in cart:
                i.cart_status = 1
                i.save()
            return redirect("User:Payment")
        else:
            bookcount = tbl_booking.objects.filter(user=request.session["uid"],booking_status=0).count()
            if bookcount > 0:
                book = tbl_booking.objects.get(user=request.session["uid"],booking_status=0)
                request.session["bookingid"] = book.id
                cart = tbl_cart.objects.filter(booking=book)
                for i in cart:
                    total_stock = tbl_stock.objects.filter(stock_plantid=i.plant.id).aggregate(total=Sum('stock_count'))['total']
                    total_cart = tbl_cart.objects.filter(plant=i.plant.id, cart_status=1).aggregate(total=Sum('cart_qty'))['total']
                    # print(total_stock)
                    # print(total_cart)
                    if total_stock is None:
                        total_stock = 0
                    if total_cart is None:
                        total_cart = 0
                    total =  total_stock - total_cart
                    i.total_stock = total
                return render(request,"User/MyCart.html",{'cartdata':cart})
            else:
                return render(request,"User/MyCart.html")
    else:
        redirect("Guest:login")
        

def DelCart(request,did):
   tbl_cart.objects.get(id=did).delete()
   return redirect("User:Mycart")

def CartQty(request):
    if "uid" in request.session:
        qty=request.GET.get('QTY')
        cartid=request.GET.get('ALT')
        cartdata=tbl_cart.objects.get(id=cartid)
        cartdata.cart_qty=qty
        cartdata.save()
        return redirect("User:Mycart")   
    else:
        redirect("Guest:login")

def Payment(request):
    if "uid" in request.session:
        bookingdata = tbl_cart.objects.filter(booking=request.session["bookingid"]).first()
        amt = bookingdata.booking.booking_amount
        if request.method == "POST":
            buyer_name = bookingdata.booking.user.user_name
            buyer_email = bookingdata.booking.user.user_email
            total_amount = bookingdata.booking.booking_amount
            booking_date = bookingdata.booking.booking_date
            seller_name = bookingdata.plant.plant_sellerid.seller_name
            seller_email = bookingdata.plant.plant_sellerid.seller_email
            seller_contact = bookingdata.plant.plant_sellerid.seller_contact
            plant_names = bookingdata.plant.plant_name
    
            booking_number = random.randint(100000, 999999)
    
            email_subject = f"Booking Confirmation - {booking_number}"
            email_body = (
            f"Dear {buyer_name},\n\n"
            f"We are pleased to confirm your booking from {seller_name}.\n\n"
            f"Booking Details:\n"
            f"Booking Number: {booking_number}\n"
            f"Plants Ordered: {plant_names}\n"
            f"Total Amount: ${total_amount}\n"
            f"Booking Date: {booking_date}\n\n"
            f"If you have any questions, feel free to contact us.\n\n"
            f"Best regards,\n"
            f"{seller_name}\n"
            f"Contact: {seller_contact}\n"
            f"Email: {seller_email}"
            )
    
            send_mail(email_subject, email_body, settings.EMAIL_HOST_USER, [buyer_email])
            bk = tbl_booking.objects.get(id=request.session["bookingid"])
            bk.booking_status = 2
            bk.save()
            return redirect("User:loader")
        else:
            return render(request,"User/Payment.html",{"total":amt})
    else:
        redirect("Guest:login")


def loader(request):
    if "uid" in request.session:
        return render(request,"User/Loader.html")
    else:
        redirect("Guest:login")

def paymentsuc(request):
    if "uid" in request.session:
        return render(request,"User/Payment_suc.html")
    else:
        redirect("Guest:login")

def rating(request,mid):
    parray=[1,2,3,4,5]
    mid=mid
    counts=0
    counts=stardata=tbl_rating.objects.filter(plant=mid).count()
    if counts>0:
        res=0
        stardata=tbl_rating.objects.filter(plant=mid).order_by('-datetime')
        for i in stardata:
            res=res+i.rating_data
        avg=res//counts
        # print(avg)
        return render(request,"User/Rating.html",{'mid':mid,'data':stardata,'ar':parray,'avg':avg,'count':counts})
    else:
         return render(request,"User/Rating.html",{'mid':mid})

def ajaxstar(request):
    parray=[1,2,3,4,5]
    rating_data=request.GET.get('rating_data')
    user_review=request.GET.get('user_review')
    pid=request.GET.get('pid')
    # wdata=tbl_booking.objects.get(id=pid)
    tbl_rating.objects.create(user=tbl_user.objects.get(id=request.session["uid"]),user_review=user_review,rating_data=rating_data,plant=tbl_plant.objects.get(id=pid))
    stardata=tbl_rating.objects.filter(plant=pid).order_by('-datetime')
    return render(request,"User/AjaxRating.html",{'data':stardata,'ar':parray})

def starrating(request):
    if "uid" in request.session:
        r_len = 0
        five = four = three = two = one = 0
        # cdata = tbl_booking.objects.get(id=request.GET.get("pdt"))
        rate = tbl_rating.objects.filter(plant=request.GET.get("pdt"))
        ratecount = tbl_rating.objects.filter(plant=request.GET.get("pdt")).count()
        for i in rate:
            if int(i.rating_data) == 5:
                five = five + 1
            elif int(i.rating_data) == 4:
                four = four + 1
            elif int(i.rating_data) == 3:
                three = three + 1
            elif int(i.rating_data) == 2:
                two = two + 1
            elif int(i.rating_data) == 1:
                one = one + 1
        else:
            five = four = three = two = one = 0
        result = {"five":five,"four":four,"three":three,"two":two,"one":one,"total_review":ratecount}
        return JsonResponse(result)
    else:
        redirect("Guest:login")

# Load the pre-trained model
Model_Path = 'Assets/Model/model2.h5'
model = load_model(Model_Path)

def diseasedetection(request):
    if request.method == 'GET':
        return render(request, 'User/DiseaseDetection.html')

    if request.method == 'POST':
        uploaded_image = request.FILES["imagefile"]

        # Save uploaded image temporarily
        # temp_image_path = "Assets/Detection/Input/temp_image.jpg"
        # with open(temp_image_path, "wb") as f:
        #     for chunk in uploaded_image.chunks():
        #         f.write(chunk)

        try:
            # Handle file upload
            imagefile = request.FILES['imagefile']
            fs = FileSystemStorage(location='static/uploads/')  # Save files to static/uploads directory
            filename = fs.save(imagefile.name, imagefile)
            image_path = os.path.join(fs.location, filename)

            # Preprocess the image
            image = cv2.imread(image_path)
            if image is None:
                raise ValueError("Uploaded file is not a valid image.")
            
            img_height, img_width = 64, 64  # Replace with your model's input dimensions
            image_resized = cv2.resize(image, (img_width, img_height))
            image_array = np.expand_dims(image_resized, axis=0)
            image_array = image_array / 255.0  # Normalize if required by the model

            # Predict the class
            predictions = model.predict(image_array)
            predicted_class_index = np.argmax(predictions, axis=1)

            # Class names (ensure this matches your training order)
            class_names = [
                'Bacterial_spot', 'Early_blight', 'Late_blight', 'Leaf_Mold', 
                'Septoria leaf spot', 'Spider_mites', 'Two spotted spider mite', 
                'Target_Spot', 'Yellow Leaf Curl Virus', 'JHJ'
            ]
            predicted_class_name = class_names[predicted_class_index[0]]

            # Render the result
            context = {
                'prediction': predicted_class_name,
                'imagePath': fs.url(filename)  # URL for displaying the image
            }
            return render(request, 'User/DiseaseDetection.html', context)

        except Exception as e:
            # Handle errors and show a friendly message
            context = {
                'error': f"An error occurred: {str(e)}"
            }
            return render(request, 'User/DiseaseDetection.html', context)

def ajaxsearchplant(request):
    sid = request.GET.get("sid")
    plant = tbl_plant.objects.filter(plant_name__istartswith=request.GET.get("plant"))
    ar=[1,2,3,4,5]
    parry=[]
    avg=0
    for i in plant:
        tot=0
        ratecount=tbl_rating.objects.filter(plant=i.id).count()
        if ratecount>0:
            ratedata=tbl_rating.objects.filter(plant=i.id)
            for j in ratedata:
                tot=tot+j.rating_data
                avg=tot//ratecount
                #print(avg)
            parry.append(avg)
        else:
            parry.append(0)
            # print(parry)
    datas=zip(plant,parry)
    return render(request,"User/AjaxSearchPlant.html",{"plant":datas,"sid":sid,"ar":ar})

def delivered(request, id):
    cart = tbl_cart.objects.filter(booking=id).first()
    seller_email = cart.plant.plant_sellerid.seller_email
    seller_name = cart.plant.plant_sellerid.seller_name
    buyer_name = cart.booking.user.user_name
    email_subject = "Order Delivered Notification"
    email_body = (
        f"Dear {seller_name},\n\n"
        f"The order for {buyer_name} has been delivered successfully.\n\n"
        f"Best regards,\n"
        f"Your Team"
    )

    send_mail(email_subject, email_body, settings.EMAIL_HOST_USER, [seller_email])

    book = tbl_booking.objects.get(id=id)
    book.booking_status = 3
    book.save()
    return redirect("User:MyBooking")

def logout(request):
    del request.session['uid']
    return redirect("Guest:login")