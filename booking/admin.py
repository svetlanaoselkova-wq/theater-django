from django.contrib import admin
from .models import Booking
@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ('code', 'user', 'performance', 'row', 'seat', 'price')
    readonly_fields = ('code', 'created_at')
