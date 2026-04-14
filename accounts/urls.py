from django.urls import path
from . import views
from django.contrib.auth import views as auth_views

urlpatterns = [

   
    path('seller-signup/', views.seller_signup, name='seller_signup'),
    # In your main urls.py or accounts/urls.py
path('login/', views.customer_login, name='login'),
path('seller-login/', views.seller_login, name='seller_login'),
  path('seller-pending/', views.seller_pending, name='seller_pending'), 
path('signup/', views.signup, name='signup'),
path('check-seller-status/', views.check_seller_status, name='check_seller_status'),
]