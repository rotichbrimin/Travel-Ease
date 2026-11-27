from django.shortcuts import render, redirect




# Create your views here.

def about(request):
    return render(request, 'about.html')
def blog_details(request):
    return render(request, 'blog_details.html')
def blog(request):
    return render(request, 'blog.html')
def booking(request):
    return render(request, 'booking.html')
def contact(request):
    return render(request, 'contact.html')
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
def tour_details(request):
    return render(request, 'tour_details.html')
def tours(request):
    return render(request, 'tours.html')
# def base(request):
#     return render(request, 'base.html')


def admin_manage_booking(request, booking_id):
    booking = get_object_or_404(Booking, id=booking_id)

    context = {
        'booking': booking
    }

    return render(request, 'admin_manage_booking.html', context)




from .models import Booking, Comment

def blog_details(request):
    if request.method == "POST":
        name = request.POST.get("name")
        email = request.POST.get("email")
        website = request.POST.get("website")
        comment_text = request.POST.get("comment")

        # Save to database
        Comment.objects.create(
            name=name,
            email=email,
            website=website,
            comment=comment_text
        )

        return redirect('blog_details')  # Redirect prevents resubmission

    return render(request, "blog_details.html")






from .models import ContactMessage
from django.contrib import messages

def contact(request):
    if request.method == "POST":
        ContactMessage.objects.create(
            name=request.POST.get("name"),
            email=request.POST.get("email"),
            subject=request.POST.get("subject"),
            message=request.POST.get("message")
        )
        
        messages.success(request, "Your message has been sent successfully!")
        return redirect('contact')  # prevent form resubmission

    return render(request, "contact.html")




# from django.contrib import messages
# from datetime import datetime
# from .models import TripBooking

# def index(request):
#     if request.method == "POST":
#         # Extract POST data
#         destination = request.POST.get("destination")
#         checkin_str = request.POST.get("checkin")
#         checkout_str = request.POST.get("checkout")
#         adults = request.POST.get("adults")
#         children = request.POST.get("children") or 0
#         tour_type = request.POST.get("tour_type")

#         # Convert string dates to datetime.date objects
#         checkin = datetime.strptime(checkin_str, "%Y-%m-%d").date()
#         checkout = datetime.strptime(checkout_str, "%Y-%m-%d").date()

#         # Validate dates
#         if checkin > checkout:
#             messages.error(request, "Return date must be after departure date!")
#             return redirect('index')

#         # Save to database
#         TripBooking.objects.create(
#             destination=destination,
#             checkin=checkin,
#             checkout=checkout,
#             adults=adults,
#             children=children,
#             tour_type=tour_type
#         )

#         # Success message
#         messages.success(request, "Your trip has been booked successfully!")
#         return redirect('index')  

#     return render(request, "index.html")




from django.core.mail import send_mail
from django.conf import settings
from django.contrib import messages
from django.shortcuts import render, redirect
from django_daraja.mpesa.core import MpesaClient




def booking(request):
    if request.method == 'POST':
        data = request.POST

        # Save booking to database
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
        
        # Validate dates
        if booking.departure_date > booking.return_date:
            messages.error(request, "Return date must be after departure date!")
            return redirect('booking')
        booking.save()

        # Send confirmation email
        subject = "Booking Confirmation - TravelEase"
        message = f"""
Hi {booking.first_name} {booking.last_name},

Thank you for booking '{booking.tour_package}' from {booking.departure_date} to {booking.return_date}.
Your booking has been received successfully. Please complete your M-Pesa payment to confirm.

Details:
- Adults: {booking.adults}
- Children: {booking.children}
- Infants: {booking.infants}
- Payment Method: M-Pesa
- Amount: KES {booking.mpesa_amount}

We look forward to seeing you!

Regards,
TravelEase Team
"""     
        try:
            send_mail(
                subject,
                message,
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
        try:
            # MPesa payment
            client = MpesaClient()
            mpesa_phone = data.get('mpesa_phone')
            mpesa_amount = int(data.get('mpesa_amount'))

            response = client.stk_push(
                mpesa_phone,
                mpesa_amount,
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
        
        messages.success(request, "Your booking has been received. Check your phone for the M-Pesa payment prompt.")
        return redirect('booking')

    return render(request, 'booking.html')


def booking_view(request, booking_id):
    booking = Booking.objects.get(id=booking_id)
    return render(request, "booking.html", {"booking": booking})




from django.contrib import messages
from .models import TourBooking

def tour_details(request):
    if request.method == "POST":
        print("POST DATA:", request.POST)
        travel_date = request.POST.get("travel_date")
        adults = request.POST.get("adults")
        full_name = request.POST.get("full_name")
        email = request.POST.get("email")
        phone = request.POST.get("phone")
        special_requests = request.POST.get("special_requests")

        # Save booking to database
        TourBooking.objects.create(
            travel_date=travel_date,
            adults=adults,
            full_name=full_name,
            email=email,
            phone=phone,
            special_requests=special_requests,
        )

        messages.success(request, "Your booking request has been received!")
        return redirect("tour_details")

    return render(request, "tour_details.html")



from django.shortcuts import render, redirect, get_object_or_404
from .models import Booking
from django.contrib import messages

def admin_dashboard(request):
    bookings = Booking.objects.all().order_by('id')
    return render(request, 'admin_dashboard.html', {'bookings': bookings})



from django.contrib.auth import logout
from django.contrib.auth.decorators import login_required


@login_required(login_url='admin_login')
def admin_dashboard(request):
    if not request.user.is_staff:
        messages.error(request, "You are not authorized")
        return redirect('admin_login')

    # Immediately log the user out
    logout(request)

    # Redirect to login page
    messages.info(request, "Please login again to continue")
    return redirect('admin_login')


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
    return render(request,"admin_add_booking.html")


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

    return render(request, 'admin_update_booking.html', {'booking': booking})


def admin_delete_booking(request, booking_id):
    booking = get_object_or_404(Booking, id=booking_id)
    booking.delete()
    messages.success(request, "Booking deleted successfully")
    return redirect('admin_manage_booking', booking_id=booking.id)


def confirm_booking(request, booking_id):
    booking = get_object_or_404(Booking, id=booking_id)
    booking.status = 'confirmed'
    booking.save()
    messages.success(request, "Booking confirmed")
    return redirect('admin_manage_booking', booking_id=booking.id)


def cancel_booking(request, booking_id):
    booking = get_object_or_404(Booking, id=booking_id)
    booking.status = 'cancelled'
    booking.save()
    messages.success(request, "Booking cancelled")
    return redirect('admin_manage_booking', booking_id=booking.id)

def confirm_payment(request, booking_id):
    booking = get_object_or_404(Booking, id=booking_id)
    booking.payment_status = 'confirmed'
    booking.save()
    messages.success(request, "Payment confirmed")
    return redirect('admin_manage_booking', booking_id=booking.id)


def pending_payment(request, booking_id):
    booking = get_object_or_404(Booking, id=booking_id)
    booking.payment_status = 'pending'
    booking.save()
    messages.success(request, "Payment marked as pending")
    return redirect('admin_manage_booking', booking_id=booking.id)


def cancel_payment(request, booking_id):
    booking = get_object_or_404(Booking, id=booking_id)
    booking.payment_status = 'cancelled'
    booking.save()
    messages.success(request, "Payment cancelled")
    return redirect('admin_manage_booking', booking_id=booking.id)


from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from django.contrib import messages

def admin_login(request):
    if request.user.is_authenticated and request.user.is_staff:
        return redirect('admin_dashboard')

    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)
        if user and user.is_staff:
            login(request, user)
            return redirect('admin_dashboard')
        else:
            messages.error(request, "Invalid credentials or not authorized")

    return render(request, 'login.html')


@login_required(login_url='admin_login')
def admin_logout(request):
    logout(request)
    messages.success(request, "Logged out successfully")
    return redirect('admin_login')


@login_required(login_url='admin_login')
def admin_dashboard(request):
    if not request.user.is_staff:
        messages.error(request, "You are not authorized")
        return redirect('admin_login')

    # existing code to fetch bookings
    bookings = Booking.objects.all().order_by('-created_at')
    return render(request, 'admin_dashboard.html', {'bookings': bookings})
