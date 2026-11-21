from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from decimal import Decimal
import urllib.parse

from .models import SoundProfile, Package, Booking, EventInquiry, CustomerReview, GalleryItem
from .forms import BookingForm, PaymentConfirmationForm, EventInquiryForm, CustomerReviewForm, RegisterForm

ADDON_PRICING = {
    'Sharpy 380W Moving Heads (4x)': Decimal('4000.00'),
    'Heavy Truss Light Overhead Bar': Decimal('5000.00'),
    'High-Density DMX Smoke & Fog Jet': Decimal('2000.00'),
    'Dual CO2 Cryo Stage Blaster': Decimal('3500.00'),
    'Extra Pair of 18" Horn Subwoofers': Decimal('6000.00'),
    '62.5 kVA Silent DG Generator Support': Decimal('8000.00'),
    'Live Stage Monitor & Wireless Mic Pack': Decimal('2500.00'),
}

def home_view(request):
    packages = Package.objects.filter(is_active=True)[:3]
    featured_gallery = GalleryItem.objects.filter(is_featured=True)[:6]
    if not featured_gallery:
        featured_gallery = GalleryItem.objects.all()[:6]
    reviews = CustomerReview.objects.filter(is_approved=True)[:4]
    
    inquiry_form = EventInquiryForm()
    if request.method == 'POST' and 'submit_inquiry' in request.POST:
        inquiry_form = EventInquiryForm(request.POST)
        if inquiry_form.is_valid():
            inquiry_form.save()
            messages.success(request, "Dhanyawad! Your inquiry has been sent to Harshal Mane. Our sound engineer will call you shortly.")
            return redirect('home')

    context = {
        'packages': packages,
        'featured_gallery': featured_gallery,
        'reviews': reviews,
        'inquiry_form': inquiry_form,
    }
    return render(request, 'sound_app/home.html', context)


def about_view(request):
    reviews = CustomerReview.objects.filter(is_approved=True)[:3]
    return render(request, 'sound_app/about.html', {'reviews': reviews})


def packages_view(request):
    packages = Package.objects.filter(is_active=True)
    return render(request, 'sound_app/packages.html', {
        'packages': packages,
        'addon_pricing': ADDON_PRICING
    })


def booking_view(request):
    # Pre-select package from query params (e.g. ?package=silver)
    package_slug = request.GET.get('package')
    initial_package = None
    if package_slug:
        initial_package = Package.objects.filter(slug=package_slug, is_active=True).first()

    if request.method == 'POST':
        form = BookingForm(request.POST)
        if form.is_valid():
            booking = form.save(commit=False)
            if request.user.is_authenticated:
                booking.user = request.user

            # Calculate Pricing
            pkg = booking.package
            base = pkg.base_price if pkg else Decimal('15000.00')
            advance_req = pkg.advance_amount if pkg else Decimal('3000.00')
            
            addons_str = request.POST.get('selected_addons', '')
            addon_total = Decimal('0.00')
            if addons_str:
                selected_list = [a.strip() for a in addons_str.split(',') if a.strip()]
                for item in selected_list:
                    if item in ADDON_PRICING:
                        addon_total += ADDON_PRICING[item]
                booking.selected_addons = ", ".join(selected_list)

            booking.total_amount = base + addon_total
            booking.advance_required = advance_req
            booking.balance_due = booking.total_amount
            booking.save()

            messages.success(request, f"Booking request #{booking.booking_id} created! Please complete advance payment to lock your date.")
            return redirect('booking_payment', booking_id=booking.booking_id)
        else:
            messages.error(request, "Please check the highlighted form errors.")
    else:
        initial_data = {}
        if initial_package:
            initial_data['package'] = initial_package
        if request.user.is_authenticated:
            initial_data['full_name'] = f"{request.user.first_name} {request.user.last_name}".strip() or request.user.username
            initial_data['email'] = request.user.email

        form = BookingForm(initial=initial_data)

    packages = Package.objects.filter(is_active=True)
    return render(request, 'sound_app/booking.html', {
        'form': form,
        'packages': packages,
        'initial_package': initial_package,
        'addon_pricing': ADDON_PRICING,
    })


def booking_payment_view(request, booking_id):
    booking = get_object_or_404(Booking, booking_id=booking_id)
    profile = SoundProfile.objects.first()
    upi_id = profile.upi_id if (profile and profile.upi_id) else "9175136546-2@ybl"
    
    # Construct standard UPI Intent Link with actual dynamic amount
    payee_name = urllib.parse.quote("Harshal Mane")
    note = urllib.parse.quote(f"Booking {booking.booking_id}")
    amt = f"{booking.advance_required:.2f}"
    
    # Universal UPI link & specific app links
    upi_intent_url = f"upi://pay?pa={upi_id}&pn={payee_name}&am={amt}&cu=INR&tn={note}"
    phonepe_intent_url = f"phonepe://pay?pa={upi_id}&pn={payee_name}&am={amt}&cu=INR&tn={note}"
    gpay_intent_url = f"tez://upi/pay?pa={upi_id}&pn={payee_name}&am={amt}&cu=INR&tn={note}"
    paytm_intent_url = f"paytmmp://pay?pa={upi_id}&pn={payee_name}&am={amt}&cu=INR&tn={note}"

    # Dynamic QR code that encodes the UPI string with the exact amount
    qr_data = urllib.parse.quote(upi_intent_url)
    qr_code_url = f"https://api.qrserver.com/v1/create-qr-code/?size=280x280&data={qr_data}"

    if request.method == 'POST':
        form = PaymentConfirmationForm(request.POST, request.FILES, instance=booking)
        if form.is_valid():
            booking = form.save(commit=False)
            booking.advance_paid = booking.advance_required
            booking.balance_due = max(Decimal('0.00'), booking.total_amount - booking.advance_paid)
            booking.payment_status = 'ADVANCE_PAID'
            booking.booking_status = 'CONFIRMED'
            booking.save()
            
            # Requested text message format: "your booking is complete on date: <date>"
            event_date_str = booking.event_date.strftime('%d-%m-%Y')
            messages.success(request, f"Your booking is complete on date: {event_date_str}.")
            return redirect('booking_detail', booking_id=booking.booking_id)
    else:
        form = PaymentConfirmationForm(instance=booking)

    return render(request, 'sound_app/payment.html', {
        'booking': booking,
        'form': form,
        'upi_id': upi_id,
        'actual_amount': amt,
        'upi_intent_url': upi_intent_url,
        'phonepe_intent_url': phonepe_intent_url,
        'gpay_intent_url': gpay_intent_url,
        'paytm_intent_url': paytm_intent_url,
        'qr_code_url': qr_code_url,
    })


def booking_detail_view(request, booking_id):
    booking = get_object_or_404(Booking, booking_id=booking_id)
    return render(request, 'sound_app/booking_detail.html', {'booking': booking})


def gallery_view(request):
    category = request.GET.get('category', 'all')
    if category and category != 'all':
        items = GalleryItem.objects.filter(category=category)
    else:
        items = GalleryItem.objects.all()

    categories = [
        ('all', 'All Showcase'),
        ('rig', 'Sound Rigs & DJ Trucks'),
        ('linearray', 'Lloyd Lee Line Arrays'),
        ('subwoofer', 'Horn Subwoofers & Bass'),
        ('lighting', 'Sharpy Truss & Lighting'),
        ('festival', 'Ganpati & Shiv Jayanti'),
    ]

    return render(request, 'sound_app/gallery.html', {
        'items': items,
        'current_category': category,
        'categories': categories,
    })


def dolby_test_view(request):
    """Interactive Web Audio Dolby Sub Bass and Line Array Sound Tester"""
    return render(request, 'sound_app/sound_test.html')


def feedback_view(request):
    reviews = CustomerReview.objects.filter(is_approved=True)
    if request.method == 'POST':
        form = CustomerReviewForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Dhanyawad! Your feedback has been submitted successfully.")
            return redirect('feedback')
    else:
        form = CustomerReviewForm()

    return render(request, 'sound_app/feedback.html', {
        'reviews': reviews,
        'form': form
    })


def contact_view(request):
    """Replicates contact us screenshot media_1795241679039_f311b023.jpg"""
    if request.method == 'POST':
        form = EventInquiryForm(request.POST)
        if form.is_valid():
            inquiry = form.save()
            messages.success(request, f"Namaskar {inquiry.full_name}! Your audio inquiry has been received. Harshal Mane will call you within 15 minutes.")
            return redirect('contact')
    else:
        form = EventInquiryForm()

    return render(request, 'sound_app/contact.html', {'form': form})


@login_required
def my_bookings_view(request):
    bookings = Booking.objects.filter(user=request.user)
    return render(request, 'sound_app/my_bookings.html', {'bookings': bookings})


def register_view(request):
    if request.user.is_authenticated:
        return redirect('home')

    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.set_password(form.cleaned_data['password'])
            user.save()
            login(request, user)
            messages.success(request, f"Welcome to Chintamani Sound, {user.first_name or user.username}!")
            return redirect('home')
    else:
        form = RegisterForm()

    return render(request, 'sound_app/register.html', {'form': form})


def login_view(request):
    if request.user.is_authenticated:
        return redirect('home')

    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            messages.success(request, f"Welcome back, {user.first_name or user.username}!")
            next_url = request.GET.get('next', 'my_bookings')
            return redirect(next_url)
        else:
            messages.error(request, "Invalid username or password.")
    else:
        form = AuthenticationForm()

    return render(request, 'sound_app/login.html', {'form': form})


def logout_view(request):
    logout(request)
    messages.info(request, "You have been logged out.")
    return redirect('home')
