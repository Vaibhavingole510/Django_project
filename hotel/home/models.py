from django.contrib.auth.models import User
from django.db import models
import uuid

class BaseModel(models.Model):
    uid = models.UUIDField(default=uuid.uuid4, editable=False, primary_key=True)
    created_at = models.DateField(auto_now_add=True)
    updated_at = models.DateField(auto_now_add=True)

    class Meta:
        abstract = True


class Amenities(BaseModel):
    amenity_name = models.CharField(max_length=100)

    def __str__(self):
        return self.amenity_name


class Hotel(BaseModel):
    hotel_name = models.CharField(max_length=100)
    hotel_price = models.IntegerField()
    description = models.TextField()
    amenities = models.ManyToManyField(Amenities)
    room_count = models.IntegerField(default=10)

    def __str__(self):
        return self.hotel_name


class HotelImages(BaseModel):
    hotel = models.ForeignKey(
        Hotel, related_name="images", on_delete=models.CASCADE
    )
    images = models.ImageField(upload_to="hotels")


class HotelBooking(BaseModel):
    hotel = models.ForeignKey(
        Hotel, related_name="hotel_bookings", on_delete=models.CASCADE
    )
    user = models.ForeignKey(
        User, related_name="user_bookings", on_delete=models.CASCADE
    )
    start_date = models.DateField()
    end_date = models.DateField()
    booking_type = models.CharField(
        max_length=100,
        choices=(
            ('Pre Paid', 'Pre Paid'),
            ('Post Paid', 'Post Paid')
        )
    )


# ==============================================
#       NEW MODULES ADDED AS YOU REQUESTED
# ==============================================

class HotelRooms(models.Model):
    hotel = models.OneToOneField(
        Hotel,
        on_delete=models.CASCADE,
        primary_key=True,
        related_name="rooms_info"
    )
    created_at = models.DateField(auto_now_add=True)
    updated_at = models.DateField(auto_now=True)

    deluxe_rooms = models.IntegerField(default=0)
    suite_rooms = models.IntegerField(default=0)
    standard_rooms = models.IntegerField(default=0)
    max_guests_per_room = models.IntegerField(default=2)

    def __str__(self):
        return f"Rooms Info for {self.hotel.hotel_name}"


class HotelStaff(models.Model):
    hotel = models.OneToOneField(
        Hotel,
        on_delete=models.CASCADE,
        primary_key=True,
        related_name="staff_info"
    )
    created_at = models.DateField(auto_now_add=True)
    updated_at = models.DateField(auto_now=True)

    total_staff = models.IntegerField(default=0)
    managers = models.IntegerField(default=0)
    cleaners = models.IntegerField(default=0)
    receptionists = models.IntegerField(default=0)
    security_guards = models.IntegerField(default=0)

    def __str__(self):
        return f"Staff for {self.hotel.hotel_name}"


class HotelFinancials(models.Model):
    hotel = models.OneToOneField(
        Hotel,
        on_delete=models.CASCADE,
        primary_key=True,
        related_name="financials"
    )
    created_at = models.DateField(auto_now_add=True)
    updated_at = models.DateField(auto_now=True)

    yearly_revenue = models.IntegerField(default=0)
    maintenance_cost = models.IntegerField(default=0)
    salary_expenses = models.IntegerField(default=0)
    other_expenses = models.IntegerField(default=0)
    tax_paid = models.IntegerField(default=0)

    @property
    def profit(self):
        return self.yearly_revenue - (
            self.maintenance_cost +
            self.salary_expenses +
            self.other_expenses +
            self.tax_paid
        )

    def __str__(self):
        return f"Financials for {self.hotel.hotel_name}"
