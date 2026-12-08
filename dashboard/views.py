
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_POST
from django.db.models import Count, Sum, Q
from django.db.models.functions import TruncMonth
from .models import DashboardSettings
from django.contrib.auth import update_session_auth_hash
from django.contrib.auth.password_validation import validate_password

from tour.models import Booking


# Restrict access to staff members
def staff_required(view_func):
    @login_required(login_url='admin_login')
    def wrapper(request, *args, **kwargs):
        if not request.user.is_staff:
            messages.error(request, "You are not authorized")
            return redirect('admin_login')

        return view_func(request, *args, **kwargs)

    return wrapper


# Admin Login
def admin_login(request):
    if request.user.is_authenticated and request.user.is_staff:
        return redirect('admin_dashboard')

    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user and user.is_staff:
            login(request, user)
            return redirect('admin_dashboard')
        else:
            messages.error(
                request,
                "Invalid credentials or not authorized"
            )

    return render(request, 'dashboard/login.html')


# Admin Logout
@staff_required
@require_POST
def admin_logout(request):
    logout(request)
    messages.success(request, "Logged out successfully")
    return redirect('admin_login')


# # Admin Dashboard
# @staff_required
# def admin_dashboard(request):
#     bookings = Booking.objects.all().order_by('-created_at')

#     return render(request, 'dashboard/admin_dashboard.html', {
#         'bookings': bookings
#     })
# Admin Dashboard
@staff_required
def admin_dashboard(request):
    bookings = Booking.objects.all().order_by('-created_at')
    monthly_bookings = (
    Booking.objects
    .annotate(month=TruncMonth('created_at'))
    .values('month')
    .annotate(total=Count('id'))
    .order_by('month')
    )
    monthly_revenue = (
    Booking.objects
    .filter(payment_status='confirmed')
    .annotate(month=TruncMonth('created_at'))
    .values('month')
    .annotate(total=Sum('mpesa_amount'))
    .order_by('month')
    )
    monthly_revenue = list(monthly_revenue)

    monthly_revenue_labels = [
        revenue['month'].strftime('%b %Y')
        for revenue in monthly_revenue
    ]

    monthly_revenue_totals = [
        float(revenue['total'] or 0)
        for revenue in monthly_revenue
    ]
    monthly_bookings = list(monthly_bookings)

    monthly_booking_labels = [
        booking['month'].strftime('%b %Y')
        for booking in monthly_bookings
    ]

    monthly_booking_totals = [
        booking['total']
        for booking in monthly_bookings
    ]

    total_bookings = Booking.objects.count()

    confirmed_bookings = Booking.objects.filter(
        status='confirmed'
    ).count()

    pending_bookings = Booking.objects.filter(
    status='pending'
    ).count()

    cancelled_bookings = Booking.objects.filter(
    status='cancelled'
    ).count()

    confirmed_payment = Booking.objects.filter(
            payment_status = 'confirmed'
        ).count()
    
    pending_payment = Booking.objects.filter(
        payment_status = 'pending'
    ).count()

    cancelled_payment = Booking.objects.filter(
        payment_status = 'cancelled'
    ).count()
    
    total_revenue = Booking.objects.filter(
        payment_status='confirmed'
    ).aggregate(
        total=Sum('mpesa_amount')
    )['total'] or 0

    return render(request, 'dashboard/admin_dashboard.html', {
        'bookings': bookings,
        'total_bookings': total_bookings,
        'confirmed_bookings': confirmed_bookings,
        'total_revenue': total_revenue,
        'pending_bookings': pending_bookings,
        'cancelled_bookings': cancelled_bookings,
        'confirmed_payment':confirmed_payment,
        'pending_payment':pending_payment,
        'cancelled_payment':cancelled_payment,
        'monthly_booking_labels': monthly_booking_labels,
        'monthly_booking_totals': monthly_booking_totals,
        'monthly_revenue_labels': monthly_revenue_labels,
        'monthly_revenue_totals': monthly_revenue_totals,
    })

@staff_required
def admin_bookings(request):
    bookings = Booking.objects.all().order_by('-created_at')

    return render(request, 'dashboard/bookings.html', {
        'bookings': bookings,
    })

# View Booking Details
@staff_required
def admin_manage_booking(request, booking_id):
    booking = get_object_or_404(Booking, id=booking_id)

    return render(request, 'dashboard/admin_manage_booking.html', {
        'booking': booking
    })


# Add Booking
@staff_required
def admin_add_booking(request):
    if request.method == "POST":
        Booking.objects.create(
            tour_package=request.POST.get('tour_package'),
            tour_duration=request.POST.get('tour_duration'),
            departure_date=request.POST.get('departure_date'),
            return_date=request.POST.get('return_date'),
            adults=request.POST.get('adults'),
            children=request.POST.get('children'),
            infants=request.POST.get('infants'),
            first_name=request.POST.get('first_name'),
            last_name=request.POST.get('last_name'),
            email=request.POST.get('email'),
            phone=request.POST.get('phone'),
            nationality=request.POST.get('nationality'),
            mpesa_name=request.POST.get('mpesa_name'),
            mpesa_phone=request.POST.get('mpesa_phone'),
            mpesa_amount=request.POST.get('mpesa_amount'),
        )

        messages.success(request, "Booking added successfully")
        return redirect('admin_dashboard')

    return render(request, 'dashboard/admin_add_booking.html')


# Update Booking
@staff_required
def admin_update_booking(request, booking_id):
    booking = get_object_or_404(Booking, id=booking_id)

    if request.method == "POST":
        booking.tour_package = request.POST.get('tour_package')
        booking.departure_date = request.POST.get('departure_date')
        booking.return_date = request.POST.get('return_date')
        booking.adults = request.POST.get('adults')
        booking.status = request.POST.get('status')
        booking.payment_status = request.POST.get('payment_status')

        booking.save()

        messages.success(request, "Booking updated successfully")
        return redirect('admin_dashboard')

    return render(request, 'dashboard/admin_update_booking.html', {
        'booking': booking
    })


# Delete Booking
@staff_required
@require_POST
def admin_delete_booking(request, booking_id):
    booking = get_object_or_404(Booking, id=booking_id)
    booking.delete()

    messages.success(request, "Booking deleted successfully")
    return redirect('admin_dashboard')


# Confirm Booking
@staff_required
@require_POST
def confirm_booking(request, booking_id):
    booking = get_object_or_404(Booking, id=booking_id)
    booking.status = 'confirmed'
    booking.save()

    messages.success(request, "Booking confirmed")
    return redirect('admin_manage_booking', booking_id=booking.id)


# Cancel Booking
@staff_required
@require_POST
def cancel_booking(request, booking_id):
    booking = get_object_or_404(Booking, id=booking_id)
    booking.status = 'cancelled'
    booking.save()

    messages.success(request, "Booking cancelled")
    return redirect('admin_manage_booking', booking_id=booking.id)


# Confirm Payment
@staff_required
@require_POST
def confirm_payment(request, booking_id):
    booking = get_object_or_404(Booking, id=booking_id)
    booking.payment_status = 'confirmed'
    booking.save()

    messages.success(request, "Payment confirmed")
    return redirect('admin_manage_booking', booking_id=booking.id)


# Mark Payment as Pending
@staff_required
@require_POST
def pending_payment(request, booking_id):
    booking = get_object_or_404(Booking, id=booking_id)
    booking.payment_status = 'pending'
    booking.save()

    messages.success(request, "Payment marked as pending")
    return redirect('admin_manage_booking', booking_id=booking.id)


# Cancel Payment
@staff_required
@require_POST
def cancel_payment(request, booking_id):
    booking = get_object_or_404(Booking, id=booking_id)
    booking.payment_status = 'cancelled'
    booking.save()

    messages.success(request, "Payment cancelled")
    return redirect('admin_manage_booking', booking_id=booking.id)

# Dashboard Settings
@staff_required
def admin_settings(request):
    settings, created = DashboardSettings.objects.get_or_create(id=1)

    if request.method == 'POST':
        section = request.POST.get('section')

        if section == 'profile':
            user = request.user

            username = request.POST.get('username', '').strip()
            email = request.POST.get('email', '').strip()
            first_name = request.POST.get('first_name', '').strip()
            last_name = request.POST.get('last_name', '').strip()

            if not username or not email:
                messages.error(request, "Username and email are required.")

            elif user.__class__.objects.exclude(pk=user.pk).filter(username=username).exists():
                messages.error(request, "That username is already taken.")

            else:
                user.username = username
                user.email = email
                user.first_name = first_name
                user.last_name = last_name
                user.save()

                messages.success(request, "Administrator profile updated.")

        elif section == 'password':
            current_password = request.POST.get('current_password', '')
            new_password = request.POST.get('new_password', '')
            confirm_password = request.POST.get('confirm_password', '')

            user = request.user

            if not user.check_password(current_password):
                messages.error(request, "Your current password is incorrect.")

            elif new_password != confirm_password:
                messages.error(request, "The new passwords do not match.")

            else:
                try:
                    validate_password(new_password, user)

                    user.set_password(new_password)
                    user.save()

                    update_session_auth_hash(request, user)

                    messages.success(request, "Password updated successfully.")

                except Exception as error:
                    messages.error(request, str(error))

        elif section == 'preferences':
            default_page = request.POST.get('default_page')
            items_per_page = request.POST.get('items_per_page')
            email_notifications = request.POST.get('email_notifications') == 'on'

            if default_page not in ['dashboard', 'bookings']:
                messages.error(request, "Invalid default page.")

            elif items_per_page not in ['10', '25', '50', '100']:
                messages.error(request, "Invalid number of items per page.")

            else:
                settings.default_page = default_page
                settings.items_per_page = int(items_per_page)
                settings.email_notifications = email_notifications
                settings.save()

                messages.success(request, "Dashboard preferences updated.")

        elif section == 'website':
            website_name = request.POST.get('website_name', '').strip()
            contact_email = request.POST.get('contact_email', '').strip()
            phone_number = request.POST.get('phone_number', '').strip()
            website_description = request.POST.get('website_description', '').strip()

            if not website_name:
                messages.error(request, "Website name is required.")

            else:
                settings.website_name = website_name
                settings.contact_email = contact_email
                settings.phone_number = phone_number
                settings.website_description = website_description
                settings.save()

                messages.success(request, "Website information updated.")

    return render(request, 'dashboard/settings.html', {
        'settings': settings
    })