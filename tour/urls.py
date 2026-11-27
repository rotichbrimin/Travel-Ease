"""
URL configuration for myproject project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path,include
from tour import views



urlpatterns = [
    path('admin/', admin.site.urls),
    path('about/', views.about, name='about'),
    path('blog_details/', views.blog_details, name='blog_details'),
    path('blog/', views.blog, name='blog'),
    path('booking/', views.booking, name='booking'),
    path('contact/', views.contact, name='contact'),
    path('destination_details/', views.destination_details, name='destination_details'),
    path('destinations/', views.destinations, name='destinations'),
    path('faq/', views.faq, name='faq'),
    path('gallery/', views.gallery, name='gallery'),
    path('index/', views.index, name='index'),
    path('privacy/', views.privacy, name='privacy'),
    path('starter_page/', views.starter_page, name='starter_page'),
    path('terms/', views.terms, name='terms'),
    path('tour_details/', views.tour_details, name='tour_details'),
    path('tours/', views.tours, name='tours'),
    path('testimonials/', views.testimonials, name='testimonials'),
    
    
    path('admin-login/', views.admin_login, name='admin_login'),
    path('admin-logout/', views.admin_logout, name='admin_logout'),
    path('admin_dashboard/', views.admin_dashboard, name='admin_dashboard'),
    path('admin-add-booking/', views.admin_add_booking, name='admin_add_booking'),
    path('admin-update-booking/<int:booking_id>/', views.admin_update_booking, name='admin_update_booking'),
    path('admin-delete-booking/<int:booking_id>/', views.admin_delete_booking, name='admin_delete_booking'),
    path('confirm-booking/<int:booking_id>/', views.confirm_booking, name='confirm_booking'),
    path('cancel_booking/<int:booking_id>/', views.cancel_booking, name='cancel_booking'),
    
    path('admin_add_booking/', views.admin_add_booking, name='admin_add_booking'),
    path('confirm-payment/<int:booking_id>/', views.confirm_payment, name='confirm_payment'),
    path('pending-payment/<int:booking_id>/', views.pending_payment, name='pending_payment'),
    path('cancel-payment/<int:booking_id>/', views.cancel_payment, name='cancel_payment'),
    path('admin-manage-booking/<int:booking_id>/',views.admin_manage_booking,name='admin_manage_booking'
),

]
