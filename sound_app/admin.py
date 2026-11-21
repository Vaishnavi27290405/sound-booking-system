from django.contrib import admin
from .models import SoundProfile, Package, Booking, EventInquiry, CustomerReview, GalleryItem

admin.site.site_header = "CHINTAMANI SOUND • Dolby Systems Control Desk"
admin.site.site_title = "Chintamani Sound Admin"
admin.site.index_title = "Audio Operations, Live Bookings & Rig Management"

@admin.register(SoundProfile)
class SoundProfileAdmin(admin.ModelAdmin):
    list_display = ('brand_name', 'owner_name', 'primary_phone', 'region', 'upi_id')

@admin.register(Package)
class PackageAdmin(admin.ModelAdmin):
    list_display = ('name', 'power_rating', 'base_price', 'advance_amount', 'badge', 'is_active', 'order')
    list_editable = ('is_active', 'order', 'base_price', 'advance_amount')
    prepopulated_fields = {'slug': ('name',)}

@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ('booking_id', 'full_name', 'phone', 'occasion', 'event_date', 'package', 'total_amount', 'advance_paid', 'payment_status', 'booking_status')
    list_filter = ('booking_status', 'payment_status', 'occasion', 'event_date', 'taluka_city')
    search_fields = ('booking_id', 'full_name', 'phone', 'venue_name', 'transaction_utr')
    list_editable = ('payment_status', 'booking_status')
    readonly_fields = ('booking_id', 'created_at', 'updated_at')
    fieldsets = (
        ('Booking Reference & Status', {
            'fields': ('booking_id', 'booking_status', 'payment_status', 'user')
        }),
        ('Client Information', {
            'fields': ('full_name', 'phone', 'alt_phone', 'email')
        }),
        ('Event Particulars', {
            'fields': ('occasion', 'custom_occasion', 'event_date', 'start_time', 'end_time', 'crowd_size')
        }),
        ('Venue & Location', {
            'fields': ('venue_name', 'address', 'landmark', 'taluka_city', 'district', 'pincode')
        }),
        ('Sound Rig & Customization', {
            'fields': ('package', 'selected_addons', 'special_requirements')
        }),
        ('Financials & UPI Payment', {
            'fields': ('total_amount', 'advance_required', 'advance_paid', 'balance_due', 'payment_method', 'transaction_utr', 'payment_screenshot')
        }),
        ('Internal Administration', {
            'fields': ('admin_notes', 'created_at', 'updated_at')
        }),
    )

@admin.register(EventInquiry)
class EventInquiryAdmin(admin.ModelAdmin):
    list_display = ('full_name', 'contact_phone', 'city_venue', 'tentative_date', 'is_contacted', 'created_at')
    list_filter = ('is_contacted', 'created_at')
    search_fields = ('full_name', 'contact_phone', 'city_venue', 'email_address')
    list_editable = ('is_contacted',)

@admin.register(CustomerReview)
class CustomerReviewAdmin(admin.ModelAdmin):
    list_display = ('name', 'role_or_mandal', 'location', 'rating', 'occasion', 'is_approved', 'created_at')
    list_filter = ('rating', 'is_approved')
    list_editable = ('is_approved',)

@admin.register(GalleryItem)
class GalleryItemAdmin(admin.ModelAdmin):
    list_display = ('title', 'category', 'is_featured', 'order', 'specs')
    list_filter = ('category', 'is_featured')
    list_editable = ('is_featured', 'order')
