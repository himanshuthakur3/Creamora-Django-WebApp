from django.contrib import admin
from django.urls import path
from home import views

urlpatterns = [
   path('admin/', admin.site.urls),
   path("", views.index, name='home') ,
   path("about", views.about, name='about') ,
   path("contact_us", views.contact_us, name='contact_us'), 
   path("order", views.order, name='order'), 
   path("flavor", views.flavor, name='flavor'),  
   path("register", views.register, name="register"),
   path("login", views.loginUser, name="login"),
   path("logout", views.logoutUser, name="logout"),
   path("cart", views.cart, name="cart"),
   path("add_to_cart", views.add_to_cart, name="add_to_cart"),
   path("my_orders", views.my_orders, name="my_orders"),
   path("profile", views.profile, name="profile"),
   
   
   
   
   
]
