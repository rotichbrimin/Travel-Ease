
from django.urls import path
from . import views

urlpatterns = [
    path('login/', views.admin_login, name='admin_login'),
    path('logout/', views.admin_logout, name='admin_logout'),

    path('', views.admin_dashboard, name='admin_dashboard'),
    path('bookings/', views.admin_bookings, name='admin_bookings'),

    path('add-booking/', views.admin_add_booking, name='admin_add_booking'),
    path('manage-booking/<int:booking_id>/', views.admin_manage_booking, name='admin_manage_booking'),
    path('update-booking/<int:booking_id>/', views.admin_update_booking, name='admin_update_booking'),
    path('delete-booking/<int:booking_id>/', views.admin_delete_booking, name='admin_delete_booking'),

    path('confirm-booking/<int:booking_id>/', views.confirm_booking, name='confirm_booking'),
    path('cancel-booking/<int:booking_id>/', views.cancel_booking, name='cancel_booking'),

    path('confirm-payment/<int:booking_id>/', views.confirm_payment, name='confirm_payment'),
    path('pending-payment/<int:booking_id>/', views.pending_payment, name='pending_payment'),
    path('cancel-payment/<int:booking_id>/', views.cancel_payment, name='cancel_payment'),

    path('settings/', views.admin_settings, name='admin_settings'),
]
