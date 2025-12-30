from django.urls import path
from . import views

urlpatterns = [
    # Home
    path('', views.home, name='home'),
    
    # TikTok/YouTube Account
    path('create-account/', views.create_account, name='create_account'),
    path('success/account/<int:pk>/', views.account_success, name='account_success'),
    
    # PayPal Account
    path('create-paypal/', views.create_paypal, name='create_paypal'),
    path('success/paypal/<int:pk>/', views.paypal_success, name='paypal_success'),
    
    # Perfect Money Crypto
    path('create-perfectmoney/', views.create_perfectmoney, name='create_perfectmoney'),
    path('success/perfectmoney/<int:pk>/', views.perfectmoney_success, name='perfectmoney_success'),
    
    # Admin only
    path('dashboard/', views.dashboard, name='dashboard'),
    path('request/<int:pk>/', views.request_detail, name='request_detail'),
]
