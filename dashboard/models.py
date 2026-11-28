from django.db import models


class DashboardSettings(models.Model):
    website_name = models.CharField(max_length=100, default='TravelEase')
    contact_email = models.EmailField(blank=True)
    phone_number = models.CharField(max_length=20, blank=True)
    website_description = models.TextField(blank=True)

    default_page = models.CharField(
        max_length=20,
        choices=[
            ('dashboard', 'Dashboard'),
            ('bookings', 'Bookings'),
        ],
        default='dashboard'
    )

    items_per_page = models.PositiveIntegerField(default=10)
    email_notifications = models.BooleanField(default=True)

    def __str__(self):
        return self.website_name