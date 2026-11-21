from django.db import models
from django.contrib.auth.models import User
import uuid
import datetime

class SoundProfile(models.Model):
    brand_name = models.CharField(max_length=100, default="CHINTAMANI SOUND")
    sub_title = models.CharField(max_length=200, default="LLOYD LEE SERIES • DOLBY SOUND SYSTEMS")
    owner_name = models.CharField(max_length=100, default="Harshal Mane")
    primary_phone = models.CharField(max_length=20, default="+91 91751 36546")
    secondary_phone = models.CharField(max_length=20, default="+91 75593 80727")
    whatsapp_number = models.CharField(max_length=20, default="+91 91751 36546")
    email = models.EmailField(default="bookings@chintamanisound.in")
    instagram_handle = models.CharField(max_length=100, default="@chintamani_soundsatara")
    instagram_url = models.URLField(default="https://www.instagram.com/chintamani_soundsatara/")
    upi_id = models.CharField(max_length=50, default="9175136546-2@ybl")
    address = models.CharField(max_length=255, default="At Post Lhasurne, Taluka Koregaon, Dist. Satara 415501")
    region = models.CharField(max_length=100, default="Lhasurne, Koregaon — Satara, Maharashtra")
    coordinates = models.CharField(max_length=50, default="17.7011° N, 74.1795° E")
    about_text = models.TextField(
        default="Official live concert sound, high-excursion horn subwoofers, line arrays, and digital console acoustics for grand weddings, royal processions, and landmark festivals across Maharashtra."
    )

    def __str__(self):
        return f"{self.brand_name} - {self.owner_name}"

    class Meta:
        verbose_name = "Sound Profile"
        verbose_name_plural = "Sound Profile"


class Package(models.Model):
    name = models.CharField(max_length=100) # Simple, Silver, Gold
    slug = models.SlugField(unique=True)
    power_rating = models.CharField(max_length=50) # 3,500W, 9,000W, 24,000W+
    tagline = models.CharField(max_length=255)
    base_price = models.DecimalField(max_digits=10, decimal_places=2, default=15000.00)
    advance_amount = models.DecimalField(max_digits=10, decimal_places=2, default=3000.00)
    description = models.TextField()
    features = models.TextField(help_text="Enter one feature per line")
    badge = models.CharField(max_length=50, blank=True, help_text="e.g. Most Popular, Heavy Bass Beast")
    icon = models.CharField(max_length=50, default="bi-speaker")
    is_active = models.BooleanField(default=True)
    order = models.PositiveIntegerField(default=1)

    def get_feature_list(self):
        return [f.strip() for f in self.features.split('\n') if f.strip()]

    def __str__(self):
        return f"{self.name} ({self.power_rating}) - ₹{self.base_price}"

    class Meta:
        ordering = ['order', 'base_price']


class Booking(models.Model):
    OCCASION_CHOICES = [
        ('Wedding_Varat', 'Grand Wedding & Royal Procession (Varat)'),
        ('Haldi_Sangeet', 'Haldi & Sangeet Musical Night'),
        ('Ganesh_Utsav', 'Ganesh Festival & Visarjan Procession'),
        ('Shiv_Jayanti', 'Shiv Jayanti Grand Rally'),
        ('Gavdev_Yatra', 'Village Fair & Festival (Gavdev Yatra)'),
        ('Birthday_Party', 'Grand Birthday & Reception Party'),
        ('DJ_Concert', 'Live Concert & Stage DJ Night'),
        ('Other', 'Other Special Occasion'),
    ]

    PAYMENT_STATUS_CHOICES = [
        ('PENDING', 'Pending Payment'),
        ('ADVANCE_PAID', 'Advance Paid (Confirmed)'),
        ('FULL_PAID', 'Fully Paid'),
        ('REFUNDED', 'Refunded'),
    ]

    BOOKING_STATUS_CHOICES = [
        ('PENDING_REVIEW', 'Under Review'),
        ('CONFIRMED', 'Booking Confirmed'),
        ('RIG_DISPATCHED', 'Sound Rig Dispatched'),
        ('LIVE_AT_VENUE', 'Live At Venue'),
        ('COMPLETED', 'Event Completed'),
        ('CANCELLED', 'Cancelled'),
    ]

    booking_id = models.CharField(max_length=30, unique=True, editable=False)
    user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='bookings')
    
    # Customer Details
    full_name = models.CharField(max_length=150)
    phone = models.CharField(max_length=20)
    alt_phone = models.CharField(max_length=20, blank=True)
    email = models.EmailField(blank=True)
    
    # Event Details
    occasion = models.CharField(max_length=50, choices=OCCASION_CHOICES, default='Wedding_Varat')
    custom_occasion = models.CharField(max_length=150, blank=True)
    event_date = models.DateField()
    start_time = models.TimeField(null=True, blank=True)
    end_time = models.TimeField(null=True, blank=True)
    
    # Location
    venue_name = models.CharField(max_length=200)
    address = models.TextField()
    landmark = models.CharField(max_length=150, blank=True)
    taluka_city = models.CharField(max_length=100, default='Koregaon')
    district = models.CharField(max_length=100, default='Satara')
    pincode = models.CharField(max_length=10, default='415501')
    crowd_size = models.CharField(max_length=100, blank=True, help_text="Estimated crowd count")
    
    # Package & Addons
    package = models.ForeignKey(Package, on_delete=models.SET_NULL, null=True, related_name='bookings')
    selected_addons = models.TextField(blank=True, help_text="Comma-separated add-on items")
    special_requirements = models.TextField(blank=True)
    
    # Financials
    total_amount = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)
    advance_required = models.DecimalField(max_digits=10, decimal_places=2, default=3000.00)
    advance_paid = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)
    balance_due = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)
    
    # Real-Time Payment
    payment_status = models.CharField(max_length=30, choices=PAYMENT_STATUS_CHOICES, default='PENDING')
    payment_method = models.CharField(max_length=50, default='UPI_QR')
    transaction_utr = models.CharField(max_length=100, blank=True, help_text="UPI 12-digit UTR / Ref Number")
    payment_screenshot = models.ImageField(upload_to='payments/', blank=True, null=True)
    razorpay_order_id = models.CharField(max_length=100, blank=True, default="", help_text="Razorpay Order ID")
    razorpay_payment_id = models.CharField(max_length=100, blank=True, default="", help_text="Razorpay Payment ID")
    razorpay_signature = models.CharField(max_length=255, blank=True, default="", help_text="Razorpay HMAC Signature")
    
    # Operation Status
    booking_status = models.CharField(max_length=30, choices=BOOKING_STATUS_CHOICES, default='PENDING_REVIEW')
    admin_notes = models.TextField(blank=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def save(self, *args, **kwargs):
        if not self.booking_id:
            curr_year = datetime.date.today().year
            rand_suffix = str(uuid.uuid4().hex[:6]).upper()
            self.booking_id = f"CS-{curr_year}-{rand_suffix}"
        
        if self.total_amount:
            self.balance_due = max(0, float(self.total_amount) - float(self.advance_paid))
            
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.booking_id} - {self.full_name} ({self.occasion}) - {self.event_date}"

    class Meta:
        ordering = ['-created_at']


class EventInquiry(models.Model):
    """Exact contact form matching user screenshot"""
    full_name = models.CharField(max_length=150)
    contact_phone = models.CharField(max_length=20)
    email_address = models.EmailField()
    tentative_date = models.CharField(max_length=50)
    city_venue = models.CharField(max_length=150)
    audio_requirements = models.TextField()
    is_contacted = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Inquiry from {self.full_name} ({self.contact_phone}) - {self.city_venue}"

    class Meta:
        ordering = ['-created_at']
        verbose_name = "Event Inquiry"
        verbose_name_plural = "Event Inquiries"


class CustomerReview(models.Model):
    name = models.CharField(max_length=120)
    role_or_mandal = models.CharField(max_length=150, default="Event Organizer")
    location = models.CharField(max_length=100, default="Satara")
    occasion = models.CharField(max_length=120, default="Grand Wedding")
    rating = models.PositiveSmallIntegerField(default=5)
    comment = models.TextField()
    is_approved = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} ({self.rating}★) - {self.location}"

    class Meta:
        ordering = ['-created_at']


class GalleryItem(models.Model):
    CATEGORY_CHOICES = [
        ('all', 'All Showcase'),
        ('rig', 'Sound Rigs & DJ Trucks'),
        ('linearray', 'Lloyd Lee Line Arrays'),
        ('subwoofer', 'Horn Subwoofers & Bass'),
        ('lighting', 'Sharpy Truss & Stage Lighting'),
        ('festival', 'Ganpati & Shiv Jayanti Festivals'),
    ]

    title = models.CharField(max_length=150)
    category = models.CharField(max_length=50, choices=CATEGORY_CHOICES, default='rig')
    image_static_path = models.CharField(max_length=255, help_text="Path in static/images/gallery/ e.g. front_full_rig.jpg")
    image_file = models.ImageField(upload_to='gallery/', blank=True, null=True)
    description = models.CharField(max_length=255, blank=True)
    specs = models.CharField(max_length=200, blank=True, help_text="e.g. 24,000W Lloyd Lee Series • 18-inch High Excursion Horns")
    is_featured = models.BooleanField(default=False)
    order = models.PositiveIntegerField(default=1)

    def get_image_url(self):
        if self.image_file:
            return self.image_file.url
        return f"/static/images/gallery/{self.image_static_path}"

    def __str__(self):
        return f"{self.title} ({self.get_category_display()})"

    class Meta:
        ordering = ['order', 'id']
