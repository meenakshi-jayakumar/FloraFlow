from django.urls import path,include
from Admin import views
app_name="Admin"
urlpatterns = [
    path('homepage/',views.homepage,name="homepage"),

    path('dist/',views.dist,name="dist"),
    path('district/<int:id>',views.district,name="district"),
    path('eddistrict/<int:id>',views.eddistrict,name="eddistrict"),
    path('brand/',views.brand,name="brand"),
    path('brandd/<int:id>',views.brandd,name="brandd"),
    path('category/',views.category,name="category"),
    path('cat/<int:id>',views.cat,name="cat"),
    path('reg/',views.reg,name="reg"),
    path('dist/',views.dist,name="dist"),
    path('place/',views.place,name="place"),
    path('delplace/<int:id>',views.delplace,name="delplace"),
    path('edplace/<int:id>',views.edplace,name="edplace"),
    path('subcategory/',views.subcategory,name="subcategory"),
    path('delsubcategory/<int:id>',views.delsubcategory,name="delsubcategory"),
    path('sellerverification/',views.sellerverification,name="sellerverification"),
    path('acceptseller/',views.acceptseller,name="acceptseller"),
    path('rejectseller/',views.rejectseller,name="rejectseller"),
    path('viewcomplaint/',views.viewcomplaint,name="viewcomplaint"),
    path('viewuser/',views.viewuser,name="viewuser"),
    path('accept/<int:id>',views.accept,name="accept"),
    path('reject/<int:id>',views.reject,name="reject"),
    path('reply/<int:id>',views.reply,name="reply"),

    path('logout/',views.logout, name='logout'),
]