from django.shortcuts import render,redirect
from Guest.models import *
from Admin.models import *
from User.models import *
# Create your views here.

def signup(request):
    return render(request,'Guest/Signup.html')

def seller(request):
    dis=tbl_district.objects.all()
    if request.method=='POST':
        name=request.POST.get("txtsname")
        email=request.POST.get("txtemail")
        password=request.POST.get("txtspass")
        address=request.POST.get("txtaddr")
        contact=request.POST.get("txtc")
        placeid=tbl_place.objects.get(id=request.POST.get("sel_place"))
        confirmpassword=request.POST.get("txtscpass")
        proof=request.FILES.get("txtp")
        photo=request.FILES.get("txtph")
        logo=request.FILES.get("txtl")
        if password==confirmpassword:
            tbl_seller.objects.create(seller_name=name,seller_email=email,seller_password=password,seller_address=address,seller_contact=contact,seller_placeid=placeid,seller_proof=proof,seller_photo=photo,seller_logo=logo)
            return redirect('Guest:seller')
        else:
            return render(request,'Guest/Seller.html')
    else:
        return render(request,'Guest/Seller.html',{'district':dis})

def login(request):
    if request.method=='POST':
        admincount=tbl_admin.objects.filter(admin_email=request.POST.get("txtloge"),admin_password=request.POST.get("txtlogp")).count()
        sellercount=tbl_seller.objects.filter(seller_email=request.POST.get("txtloge"),seller_password=request.POST.get("txtlogp")).count()
        usercount=tbl_user.objects.filter(user_email=request.POST.get("txtloge"),user_password=request.POST.get("txtlogp")).count()
        if admincount>0:
            admin=tbl_admin.objects.get(admin_email=request.POST.get("txtloge"),admin_password=request.POST.get("txtlogp"))
            request.session['aid']=admin.id
            return redirect('Admin:homepage')
        elif sellercount>0:
            seller=tbl_seller.objects.get(seller_email=request.POST.get("txtloge"),seller_password=request.POST.get("txtlogp"))
            request.session['sid']=seller.id
            return redirect('Seller:homepage')
        elif usercount>0:
            user=tbl_user.objects.get(user_email=request.POST.get("txtloge"),user_password=request.POST.get("txtlogp"))
            request.session['uid']=user.id
            return redirect('User:homepage')
        else:
            return render(request,'Guest/Login.html',{'msg':'invalid'})
    else:
        return render(request,'Guest/Login.html')

def user(request):
    dis=tbl_district.objects.all()
    if request.method=='POST':
        uname=request.POST.get("txtuname")
        uemail=request.POST.get("txtue")
        upassword=request.POST.get("txtup")
        ucontact=request.POST.get("txtuc")
        uaddress=request.POST.get("txtuaddr")
        uplaceid=tbl_place.objects.get(id=request.POST.get("sel_place"))
        tbl_user.objects.create(user_name=uname,user_email=uemail,user_password=upassword,user_contact=ucontact,user_address=uaddress,user_placeid=uplaceid)        
        return redirect("Guest:user")
    else:
        return render(request,'Guest/User.html',{'district':dis})

def ajaxplace(request):
    dis=tbl_district.objects.get(id=request.GET.get("did"))
    place=tbl_place.objects.filter(district=dis)
    return render(request,"Guest/AjaxPlace.html",{"place":place})

def Index(request):
    return render(request,'Guest/Index.html')