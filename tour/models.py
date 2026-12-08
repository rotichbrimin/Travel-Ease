from django.db import models



class Comment(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    website = models.URLField(blank=True, null=True)
    comment = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} - {self.created_at}"



class ContactMessage(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    subject = models.CharField(max_length=200)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} - {self.subject}"
    
    
    
    

# class TripBooking(models.Model):
#     destination_choices = [
#         ('europe', 'Europe'),
#         ('asia', 'Asia'),
#         ('america', 'America'),
#         ('africa', 'Africa'),
#         ('oceania', 'Oceania'),
#     ]
    
#     tour_type_choices = [
#         ('adventure', 'Adventure'),
#         ('cultural', 'Cultural'),
#         ('relaxation', 'Relaxation'),
#         ('family', 'Family'),
#         ('luxury', 'Luxury'),
#     ]

#     destination = models.CharField(max_length=50, choices=destination_choices)
#     checkin = models.DateField()
#     checkout = models.DateField()
#     adults = models.PositiveIntegerField()
#     children = models.PositiveIntegerField(default=0)
#     tour_type = models.CharField(max_length=50, choices=tour_type_choices)
#     created_at = models.DateTimeField(auto_now_add=True)

#     def __str__(self):
#         return f"{self.destination} - {self.checkin} to {self.checkout}"




class Booking(models.Model):
    # Step 1: Tour & Dates
    TOUR_CHOICES = [
        ('amazing-bali-adventure', 'Amazing Bali Adventure - 7 Days'),
        ('thailand-explorer', 'Thailand Explorer - 10 Days'),
        ('vietnam-highlights', 'Vietnam Highlights - 8 Days'),
        ('cambodia-discovery', 'Cambodia Discovery - 6 Days'),
    ]
    
    STATUS_CHOICES = (
        ('pending', 'pending'),
        ('confirmed', 'confirmed'),
        ('cancelled', 'cancelled'),
    )
    status = models.CharField(
        max_length=10,
        choices=STATUS_CHOICES,
        default='pending'
    )

    tour_package = models.CharField(max_length=50, choices=TOUR_CHOICES)
    tour_duration = models.CharField(max_length=50, default="7 Days / 6 Nights", blank=True, null=True)
    departure_date = models.DateField()
    return_date = models.DateField()
    adults = models.PositiveIntegerField(default=1)
    children = models.PositiveIntegerField(default=0)
    infants = models.PositiveIntegerField(default=0)

    # Step 2: Traveler Info
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    email = models.EmailField()
    phone = models.CharField(max_length=20)
    nationality = models.CharField(max_length=50)
    dietary = models.TextField(blank=True, null=True)
    special_requests = models.TextField(blank=True, null=True)

    # Step 3: Add-ons
    travel_insurance = models.BooleanField(default=False)
    airport_transfer = models.BooleanField(default=False)
    extra_nights = models.BooleanField(default=False)
    local_guide = models.BooleanField(default=False)

    # Step 4: Payment Info
    PAYMENT_METHODS = [
        # ('credit_card', 'Credit Card'),
        # ('paypal', 'PayPal'),
        # ('bank_transfer', 'Bank Transfer'),
        ('mpesa', 'M-Pesa'),
    ]

    payment_method = models.CharField(max_length=20, choices=PAYMENT_METHODS)
    terms_agreement = models.BooleanField(default=False)

    # M-Pesa fields
    PAYMENT_STATUS_CHOICES = [
    ('pending', 'Pending'),
    ('confirmed', 'confirmed'),
    ('cancelled', 'cancelled'),
]

    payment_status = models.CharField(
        max_length=15,
        choices=PAYMENT_STATUS_CHOICES,
        default='pending'
        )
    mpesa_name = models.CharField(max_length=255, blank=True, null=True)
    mpesa_phone = models.CharField(max_length=20, blank=True, null=True)
    mpesa_amount = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.first_name} {self.last_name} - {self.tour_package}"


from django.db import models

class Tour(models.Model):
    tour_name = models.CharField(max_length=200)
    tour_duration = models.CharField(max_length=100)
    destination = models.CharField(max_length=200, blank=True, null=True)
    price = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    description = models.TextField(blank=True, null=True)

    def _str_(self):
        return self.tour_name

class TourBooking(models.Model):
    TRAVEL_DATES = [
        ("May 15-26", "May 15–26, 2024"),
        ("June 12-23", "June 12–23, 2024"),
        ("July 10-21", "July 10–21, 2024"),
        ("August 14-25", "August 14–25, 2024"),
        ("September 18-29", "September 18–29, 2024"),
        ("October 9-20", "October 9–20, 2024"),
    ]

    TRAVELERS = [
        ("1", "1 Traveler"),
        ("2", "2 Travelers"),
        ("3", "3 Travelers"),
        ("4", "4 Travelers"),
        ("5", "5 Travelers"),
        ("6+", "6+ Travelers"),
    ]

    travel_date = models.CharField(max_length=50, choices=TRAVEL_DATES)
    adults = models.CharField(max_length=10, choices=TRAVELERS)
    full_name = models.CharField(max_length=120)
    email = models.EmailField()
    phone = models.CharField(max_length=20, blank=True, null=True)
    special_requests = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.full_name} - {self.travel_date}"


