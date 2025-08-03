from django.shortcuts import render,redirect
from Admin.models import *
from Guest.models import *
from User.models import *
# Create your views here.

def homepage(request):
    if "aid" in request.session:
        return render(request,'Admin/HomePage.html')
    else:
        return redirect("Guest:login")
        
def dist(request):
    if "aid" in request.session:
        district=tbl_district.objects.all()
        if request.method=="POST":
            tbl_district.objects.create(district_name=request.POST.get("txtdname"))
            return redirect("Admin:dist")
        return render(request,'Admin/District.html',{'district':district})
    else:
       return redirect("Guest:login")

def district(request,id):
    tbl_district.objects.get(id=id).delete()
    return redirect("Admin:dist")

def eddistrict(request,id):
    dis=tbl_district.objects.get(id=id)
    if request.method=="POST":
        dis.district_name=request.POST.get("txtdname")
        dis.save()
        return redirect("Admin:dist")
    return render(request,'Admin/District.html',{'dis':dis})

def brand(request):
    if "aid" in request.session:
        brand=tbl_brand.objects.all()
        if request.method=="POST":
            tbl_brand.objects.create(brand_name=request.POST.get("txtbname"))
            return redirect("Admin:brand")
        return render(request,'Admin/Brand.html',{'brand':brand})
    else:
        redirect("Guest:login")

def brandd(request,id):
    tbl_brand.objects.get(id=id).delete()
    return redirect("Admin:brand")

def category(request):
    if "aid" in request.session:
        category=tbl_category.objects.all()
        if request.method=="POST":
            tbl_category.objects.create(category_name=request.POST.get("txtcname"))
            return redirect("Admin:category")
        return render(request,'Admin/Category.html',{'category':category})
    else:
        redirect("Guest:login")

def cat(request,id):
    tbl_category.objects.get(id=id).delete()
    return redirect("Admin:category")

def reg(request):
    if "aid" in request.session:
        if request.method=="POST":
            tbl_admin.objects.create(admin_name=request.POST.get("txtname1"),admin_email=request.POST.get("txtname2"),admin_password=request.POST.get("txtname3"))
            return redirect("Admin:reg")
        return render(request,'Admin/Registration.html')
    else:
        redirect("Guest:login")

def place(request):
    if "aid" in request.session:
        dis=tbl_district.objects.all()
        place=tbl_place.objects.all()
        if request.method == "POST":
            tbl_place.objects.create(district=tbl_district.objects.get(id=request.POST.get("sel_district")),place_name=request.POST.get("txtpname"))
            return redirect("Admin:place")
        else:
            return render(request,"Admin/Place.html",{'district':dis,'place':place})
    else:
        redirect("Guest:login")

def delplace(request,id):
    tbl_place.objects.get(id=id).delete()
    return redirect("Admin:place")

def edplace(request,id):
    dis=tbl_district.objects.all()
    plc=tbl_place.objects.get(id=id)
    if request.method=="POST":
        plc.place_name=request.POST.get("txtpname")
        plc.district=tbl_district.objects.get(id=request.POST.get("sel_district"))
        plc.save()
        return redirect("Admin:place")
    return render(request,'Admin/Place.html',{'plc':plc,'district':dis})

def subcategory(request):
    if "aid" in request.session:
        cat=tbl_category.objects.all()
        subcat=tbl_subcategory.objects.all()
        if request.method == "POST":
            tbl_subcategory.objects.create(category=tbl_category.objects.get(id=request.POST.get("sel_cat")),subcategory_name=request.POST.get("txtsubc"))
            return redirect("Admin:subcategory")
        else:
            return render(request,"Admin/SubCategory.html",{'category':cat,'subcategory':subcat})
    else:
        redirect("Guest:login")

def delsubcategory(request,id):
    tbl_subcategory.objects.get(id=id).delete()
    return redirect("Admin:subcategory")

def sellerverification(request):
    if "aid" in request.session:
        seller=tbl_seller.objects.filter(seller_status=0)
        accepted=tbl_seller.objects.filter(seller_status=1)
        rejected=tbl_seller.objects.filter(seller_status=2)
        return render(request,'Admin/SellerVerification.html',{'seller':seller,'accepted':accepted,'rejected':rejected})
    else:
        redirect("Guest:login")

def accept(request,id):
    seller=tbl_seller.objects.get(id=id)
    seller.seller_status=1
    seller.save()
    return redirect("Admin:sellerverification")

def reject(request,id):
    seller=tbl_seller.objects.get(id=id)
    seller.seller_status=2
    seller.save()
    return redirect("Admin:sellerverification")


def acceptseller(request):
    return render(request,'Admin/AcceptSeller.html')

def rejectseller(request):
    return render(request,'Admin/RejectSeller.html')

def viewcomplaint(request):
    if "aid" in request.session:
        complaint_userid=tbl_user.objects.all()
        complaint_sellerid=tbl_seller.objects.all()
        usertl=tbl_complaint.objects.filter(complaint_userid__in=complaint_userid)
        sellertl=tbl_complaint.objects.filter(complaint_sellerid__in=complaint_sellerid)
        return render(request,'Admin/ViewComplaint.html',{'usertl':usertl,'sellertl':sellertl})
    else:
        redirect("Guest:login")

def viewuser(request):
    if "aid" in request.session:
        user=tbl_user.objects.all()
        return render(request,'Admin/ViewUser.html',{'user':user})
    else:
        redirect("Guest:login")
        
def reply(request,id):
    compl=tbl_complaint.objects.get(id=id)
    if request.method == "POST":
        compl.complaint_reply=request.POST.get("textr")
        compl.complaint_status=1
        compl.save()
        return redirect("Admin:viewcomplaint")
    else:
        return render(request,'Admin/Reply.html')

def logout(request):
    del request.session['aid']
    return redirect("Guest:login")