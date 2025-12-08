from django.contrib import admin


# Register your models here.


from .models import Comment
@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'website', 'comment', 'created_at')
    search_fields = ('name', 'email', 'comment')
    list_filter = ('created_at',)





from .models import ContactMessage

@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'subject', 'message', 'created_at')
    search_fields = ('name', 'email', 'subject', 'message')
    list_filter = ('created_at',)



# from .models import TripBooking

# @admin.register(TripBooking)
# class TripBookingAdmin(admin.ModelAdmin):
#     list_display = ('destination', 'checkin', 'checkout', 'adults', 'children', 'tour_type', 'created_at')
#     search_fields = ('destination', 'tour_type')
#     list_filter = ('destination', 'tour_type', 'created_at')






from .models import Booking

@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ('first_name', 'last_name', 'email', 'phone', 'nationality', 'tour_package', 'departure_date', 'return_date', 'adults', 'children', 'infants', 'created_at')
    list_filter = ('tour_package', 'departure_date', 'created_at')
    search_fields = ('first_name', 'last_name', 'email', 'phone')



from .models import TourBooking

@admin.register(TourBooking)
class TourBookingAdmin(admin.ModelAdmin):
    list_display = ("full_name", "email", "travel_date", "adults","phone","special_requests","created_at")
    list_filter = ("travel_date", "adults", "created_at")
    search_fields = ("full_name", "email", "phone")
