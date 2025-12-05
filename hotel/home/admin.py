from django.contrib import admin
from .models import (
    Amenities,
    Hotel,
    HotelImages,
    HotelBooking,
    HotelRooms,
    HotelStaff,
    HotelFinancials
)

# Registering main models
admin.site.register(Amenities)
admin.site.register(Hotel)
admin.site.register(HotelImages)
admin.site.register(HotelBooking)

# Registering new connected modules
admin.site.register(HotelRooms)
admin.site.register(HotelStaff)
admin.site.register(HotelFinancials)
