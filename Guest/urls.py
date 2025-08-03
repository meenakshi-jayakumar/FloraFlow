from django.urls import path,include
from Guest import views
app_name="Guest"
urlpatterns = [
    path('signup/',views.signup,name="signup"),
    path('seller/',views.seller,name="seller"),
    path('login/',views.login,name="login"),
    path('user/',views.user,name="user"),
    path('ajaxplace/',views.ajaxplace,name="ajaxplace"),
    path('',views.Index,name="Index"),
]