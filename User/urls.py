from django.urls import path,include
from User import views
app_name="User"
urlpatterns = [
    path('homepage/',views.homepage,name="homepage"),

    path('myprofile/',views.myprofile,name="myprofile"),
    path('editprofile/',views.editprofile,name="editprofile"),
    path('changepassword/',views.changepassword,name="changepassword"),
    path('complaint/',views.complaint,name="complaint"),
    path('diseasedetection/',views.diseasedetection,name="diseasedetection"),
    path('ViewSeller/',views.ViewSeller,name="ViewSeller"),
    path('ViewPlant/<int:id>',views.ViewPlant,name="ViewPlant"),
    path('MyBooking/',views.MyBooking, name='MyBooking'),  
    path('MyPlant/<int:id>',views.MyPlant, name='MyPlant'),

    path('Addcart/<int:pid>/<int:sid>',views.Addcart, name='Addcart'),   
    path('Mycart/',views.Mycart, name='Mycart'),   
    path("DelCart/<int:did>", views.DelCart,name="delcart"),
    path("CartQty/", views.CartQty,name="cartqty"),

    path('loader/',views.loader, name='loader'),
    path('paymentsuc/',views.paymentsuc, name='paymentsuc'),
    path("Payment/", views.Payment,name="Payment"),

    path('rating/<int:mid>',views.rating,name="rating"),  
    path('ajaxstar/',views.ajaxstar,name="ajaxstar"),
    path('starrating/',views.starrating,name="starrating"),

    path('ajaxsearchplant/',views.ajaxsearchplant,name="ajaxsearchplant"),

    path('delivered/<int:id>',views.delivered, name='delivered'),
    path('logout/',views.logout, name='logout'),

    # path('diseaseai/',views.diseaseai,name="diseaseai"),
]