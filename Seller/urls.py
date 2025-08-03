from django.urls import path,include
from Seller import views
app_name="Seller"
urlpatterns = [
    path('homepage/',views.homepage,name="homepage"),

    path('plant/',views.plant,name="plant"),
    path('delplant/<int:id>',views.delplant,name="delplant"),
    path('addstock/<int:id>',views.addstock,name="addstock"),
    path('delstock/<int:id>',views.delstock,name="delstock"),
    path('gallery/<int:id>',views.gallery,name="gallery"),
    path('myprofile/',views.myprofile,name="myprofile"),
    path('editprofile/',views.editprofile,name="editprofile"),
    path('changepassword/',views.changepassword,name="changepassword"),
    path('complaint/',views.complaint,name="complaint"),
    path('ajaxsubcategory/',views.ajaxsubcategory,name="ajaxsubcategory"),
    path('ViewBooking/',views.ViewBooking,name="ViewBooking"),
    path('ViewPlant/<int:id>',views.ViewPlant, name='ViewPlant'),

    path('logout/',views.logout,name="logout"),
]