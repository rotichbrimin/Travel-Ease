
from django.shortcuts import render, redirect
from django.contrib import messages
from django.core.mail import send_mail
from django.conf import settings
from django_daraja.mpesa.core import MpesaClient

from .models import Booking, Comment, ContactMessage, TourBooking


# ==========================================
# STATIC PAGES
# ==========================================

def about(request):
    return render(request, 'about.html')


def blog(request):
    return render(request, 'blog.html')


def destination_details(request):
    return render(request, 'destination_details.html')


def destinations(request):
    return render(request, 'destinations.html')


def faq(request):
    return render(request, 'faq.html')


def gallery(request):
    return render(request, 'gallery.html')


def index(request):
    return render(request, 'index.html')


def privacy(request):
    return render(request, 'privacy.html')


def starter_page(request):
    return render(request, 'starter_page.html')


def terms(request):
    return render(request, 'terms.html')


def testimonials(request):
    return render(request, 'testimonials.html')


def tours(request):
    return render(request, 'tours.html')


# ==========================================
# BLOG COMMENTS
# ==========================================

def blog_details(request):
    if request.method == "POST":
        Comment.objects.create(
            name=request.POST.get("name"),
            email=request.POST.get("email"),
            website=request.POST.get("website"),
            comment=request.POST.get("comment")
        )

        return redirect('blog_details')

    return render(request, "blog_details.html")


# ==========================================
# CONTACT FORM
# ==========================================

def contact(request):
    if request.method == "POST":
        ContactMessage.objects.create(
            name=request.POST.get("name"),
            email=request.POST.get("email"),
            subject=request.POST.get("subject"),
            message=request.POST.get("message")
        )

        messages.success(
            request,
            "Your message has been sent successfully!"
        )

        return redirect('contact')

    return render(request, "contact.html")


# ==========================================
# CUSTOMER BOOKING
# ==========================================

def booking(request):
    if request.method == 'POST':
        data = request.POST

        booking = Booking(
            tour_package=data.get('tour_package'),
            tour_duration=data.get('tour_duration'),
            departure_date=data.get('departure_date'),
            return_date=data.get('return_date'),
            adults=int(data.get('adults', 1)),
            children=int(data.get('children', 0)),
            infants=int(data.get('infants', 0)),
            first_name=data.get('first_name'),
            last_name=data.get('last_name'),
            email=data.get('email'),
            phone=data.get('phone'),
            nationality=data.get('nationality'),
            dietary=data.get('dietary', ''),
            special_requests=data.get('special_requests', ''),
            travel_insurance=data.get('travel_insurance') == 'yes',
            airport_transfer=data.get('airport_transfer') == 'yes',
            extra_nights=data.get('extra_nights') == 'yes',
            local_guide=data.get('local_guide') == 'yes',
            payment_method='mpesa',
            mpesa_name=data.get('mpesa_name'),
            mpesa_phone=data.get('mpesa_phone'),
            mpesa_amount=float(data.get('mpesa_amount', 0)),
            terms_agreement=data.get('terms_agreement') == 'on',
        )

        if booking.departure_date > booking.return_date:
            messages.error(
                request,
                "Return date must be after departure date!"
            )
            return redirect('booking')

        booking.save()

        # Send booking confirmation email
        subject = "Booking Confirmation - TravelEase"

        email_message = f"""
Hi {booking.first_name} {booking.last_name},

Thank you for booking '{booking.tour_package}' from
{booking.departure_date} to {booking.return_date}.

Your booking has been received successfully.

Details:
- Adults: {booking.adults}
- Children: {booking.children}
- Infants: {booking.infants}
- Payment Method: M-Pesa
- Amount: KES {booking.mpesa_amount}

Regards,
TravelEase Team
"""

        try:
            send_mail(
                subject,
                email_message,
                settings.EMAIL_HOST_USER,
                [booking.email],
                fail_silently=False,
            )

        except Exception as e:
            print(f"Email error: {e}")

            messages.warning(
                request,
                "Your booking was received, but we could not send a confirmation email."
            )

        # Initiate M-Pesa payment
        try:
            client = MpesaClient()

            response = client.stk_push(
                data.get('mpesa_phone'),
                int(data.get('mpesa_amount')),
                'TravelEase',
                'booking',
                'https://callback.com/url'
            )

            print("M-Pesa response:", response)

        except Exception as e:
            print(f"M-Pesa error: {e}")

            messages.error(
                request,
                "Your booking was received, but we could not initiate M-Pesa payment."
            )

        messages.success(
            request,
            "Your booking has been received. Check your phone for the M-Pesa payment prompt."
        )

        return redirect('booking')

    return render(request, 'booking.html')


# ==========================================
# TOUR DETAILS BOOKING REQUEST
# ==========================================

def tour_details(request):
    if request.method == "POST":
        TourBooking.objects.create(
            travel_date=request.POST.get("travel_date"),
            adults=request.POST.get("adults"),
            full_name=request.POST.get("full_name"),
            email=request.POST.get("email"),
            phone=request.POST.get("phone"),
            special_requests=request.POST.get("special_requests"),
        )

        messages.success(
            request,
            "Your booking request has been received!"
        )

        return redirect("tour_details")

    return render(request, "tour_details.html")
