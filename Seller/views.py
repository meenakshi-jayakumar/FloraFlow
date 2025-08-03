from django.shortcuts import render,redirect
from Admin.models import *
from Guest.models import *
from Seller.models import *
from User.models import *

from django.conf import settings
from django.core.mail import send_mail

# Create your views here.
def homepage(request):
    if "sid" in request.session:
        return render(request,'Seller/HomePage.html')
    else:
        return redirect("Guest:login")

def plant(request):
    if "sid" in request.session:
        plant=tbl_plant.objects.filter(plant_sellerid=request.session['sid'])
        cat = tbl_category.objects.all()
        if request.method=='POST':
            pname=request.POST.get("txtpname")
            pdetails=request.POST.get("txtdname")
            psubcategoryid=tbl_subcategory.objects.get(id=request.POST.get("sel_subc"))
            psellerid=tbl_seller.objects.get(id=request.session['sid'])
            pprice=request.POST.get("txtprice")
            tbl_plant.objects.create(plant_name=pname,plant_details=pdetails,plant_subcategoryid=psubcategoryid,plant_sellerid=psellerid,plant_price=pprice)        
            return redirect("Seller:plant")
        return render(request,'Seller/Plant.html',{'category':cat,'plant':plant})
    else:
        return redirect("Guest:login")

def delplant(request,id):
    tbl_plant.objects.get(id=id).delete()
    return redirect("Seller:plant")

def gallery(request,id):
    gallery=tbl_gallery.objects.filter(plantid=id)
    if request.method == "POST":
        tbl_gallery.objects.create(plantid=tbl_plant.objects.get(id=id),gallery_file=request.FILES.get("txtfile"))
        return redirect("Seller:gallery",id)
    else:
        return render(request,'Seller/Gallery.html',{'gallery':gallery})

def myprofile(request):
    if "sid" in request.session:
        seller=tbl_seller.objects.get(id=request.session['sid'])
        return render(request,'Seller/MyProfile.html',{"seller":seller})
    else:
        redirect("Guest:login")

def editprofile(request):
    if "sid" in request.session:
        seller=tbl_seller.objects.get(id=request.session['sid'])
        if request.method == "POST":
            seller.seller_name=request.POST.get("txtepname")
            seller.seller_email=request.POST.get("txtepe")
            seller.seller_address=request.POST.get("txtepa")
            seller.seller_contact=request.POST.get("txtepc")
            seller.save()
            return render(request,"Seller/EditProfile.html",{'msg':"Profile Updated"})
        else:
            return render(request,'Seller/EditProfile.html',{"seller":seller})
    else:
        return redirect("Guest:login")

def changepassword(request):
    if "sid" in request.session:
        seller=tbl_seller.objects.get(id=request.session['sid'])
        if request.method == "POST":
            currentpass=request.POST.get("txtcp")
            newpass=request.POST.get("txtnp")
            confirmpass=request.POST.get("txtcpp")
            if seller.seller_password == currentpass:
                if newpass == confirmpass:
                    seller.seller_password=confirmpass
                    seller.save()
                    return render(request,"Seller/MyProfile.html",{"msg":"Password Updated..."})
                else:
                    return render(request,"Seller/ChangePassword.html",{"msg":"Confirm password error"})
            else:
                return render(request,"Seller/ChangePassword.html",{"msg":"Current password error"})
        else:
            return render(request,'Seller/ChangePassword.html')
    else:
        return redirect("Guest:login")

def addstock(request,id):
    stock=tbl_stock.objects.filter(stock_plantid=id)
    if request.method == "POST":
        tbl_stock.objects.create(stock_plantid=tbl_plant.objects.get(id=id),stock_count=request.POST.get("txtst"))
        return redirect("Seller:addstock",id)
    else:
        return render(request,'Seller/AddStock.html',{'stock':stock})

def delstock(request,id):
    tbl_stock.objects.get(id=id).delete()
    return redirect("Seller:addstock")

def ajaxsubcategory(request):
    subcategory=tbl_subcategory.objects.filter(category=request.GET.get("did"))
    return render(request,"Seller/AjaxSubcategory.html",{"subcategory":subcategory})

def complaint(request):
    if "sid" in request.session:
        seller=tbl_seller.objects.get(id=request.session['sid'])
        com=tbl_complaint.objects.filter(complaint_sellerid=seller)
        if request.method=="POST":
            tbl_complaint.objects.create(complaint_title=request.POST.get("txttit"),complaint_content=request.POST.get("txtcont"),complaint_sellerid=seller)
            return redirect("Seller:complaint")
        return render(request,'Seller/Complaint.html',{'com':com})
    else:
        return redirect("Guest:login")

def ViewBooking(request):
    if "sid" in request.session:
        booking = tbl_booking.objects.filter(tbl_cart__plant__plant_sellerid=request.session['sid'])
        return render(request,'Seller/ViewBooking.html',{'booking':booking})
    else:
       return redirect("Guest:login") 

def ViewPlant(request,id):
    booking = tbl_booking.objects.filter(tbl_cart__plant__plant_sellerid=request.session['sid'])
    return render(request,'Seller/ViewPlant.html',{'booking':booking})

def logout(request):
    del request.session['sid']
    return redirect("Guest:login")

def sentconfirmation(request,id):
    booking = tbl_booking.objects.get(id=id)
    roombooking = tbl_roombooking.objects.filter(booking=id)
    room_name = []
    for r in roombooking:
        room_name.append(r.room_details.roomtype.roomtype_type)
    user = booking.user.user_name
    user_email = booking.user.user_email
    checkin = booking.booking_checkin
    checkout = booking.booking_checkout
    nfg = booking.booking_noofguest
    amount = booking.booking_amount
    mealpack = booking.mealpackages.mealpackages_name
    tourpack = booking.tourpackages.tourpackages_name
    pickpack = booking.pickanddrophead.pickanddrophead_name
    # room = booking.roomtype.roomtype_type
    room = booking.no_of_rooms
    hotal_name = booking.hotel.hotel_name
    hotal_contact = booking.hotel.hotel_contact
    hotal_email = booking.hotel.hotel_email
    hotal_address = booking.hotel.hotel_addr
    hotel_url = booking.hotel.hotel_url
    bkno = random.randint(111111,999999)
    roomnos = []
    for count in range(0,int(room)):
        roomnos.append(random.randint(100,999))
    # print(user_email)
    if pickpack:
        send_mail(
            f"Dear {user}",  # Subject
            (f"We are delighted to confirm your upcoming stay with us at {hotal_name}! Your adventure begins here.\r\n"
            "Below you will find all the important details of your reservation.\r\n"
            "Please review them to ensure everything is as per your plans:\r\n"
            "Reservation Details:\r\n"
            f"Guest Name: {user}\r\n"
            f"Check-in Date: {checkin}\r\n"
            f"Check-out Date: {checkout}\r\n"
            f"Number of Guests: {nfg}\r\n"
            f"Room Count: {room}\r\n"
            f"Room Name: {room_name}\r\n"
            f"Rooms: {roomnos}\r\n"
            f"Meal Package: {mealpack}\r\n"
            f"Tour Package: {tourpack}\r\n"
            f"Total Amount: {amount}\r\n"
            f"Booking Number: {bkno}\r\n"
            "Please use this number in any communication with us regarding your stay.\r\n"
            "For Pick ups Contact\r\n"
            "Driver: Anoop\r\n"
            "Phone: 9876543210\r\n\n"
            "Warmest regards\r\n"
            f"Location : {hotel_url}\r\n"
            f"By\r\n{hotal_name}\r\n{hotal_address}\r\n{hotal_contact}\r\n{hotal_email}"),
            settings.EMAIL_HOST_USER,
            [user_email],
        )
    else:
        send_mail(
            f"Dear {user}",  # Subject
            (f"We are delighted to confirm your upcoming stay with us at {hotal_name}! Your adventure begins here.\r\n"
            "Below you will find all the important details of your reservation.\r\n"
            "Please review them to ensure everything is as per your plans:\r\n"
            "Reservation Details:\r\n"
            f"Guest Name: {user}\r\n"
            f"Check-in Date: {checkin}\r\n"
            f"Check-out Date: {checkout}\r\n"
            f"Number of Guests: {nfg}\r\n"
            f"Room Count: {room}\r\n"
            f"Room Name: {room_name}\r\n"
            f"Rooms: {roomnos}\r\n"
            f"Meal Package: {mealpack}\r\n"
            f"Tour Package: {tourpack}\r\n"
            f"Total Amount: {amount}\r\n"
            f"Booking Number: {bkno}\r\n"
            "Please use this number in any communication with us regarding your stay.\r\n"
            "Warmest regards\r\n"
            f"By\r\n{hotal_name}\r\n{hotal_address}\r\n{hotal_contact}\r\n{hotal_email}"),
            settings.EMAIL_HOST_USER,
            [user_email],
        )
    booking.booking_status = 4
    booking.save()
    return redirect("Hotel:userbooking")