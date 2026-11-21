import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'chintamani_web.settings')
django.setup()

from django.test import Client
from sound_app.models import Package, Booking, EventInquiry, CustomerReview

client = Client()

print("--- Testing Routes ---")
# 1. Home
r = client.get('/')
assert r.status_code == 200, f"Home failed: {r.status_code}"
print("✓ Home: 200 OK")

# 2. About
r = client.get('/about/')
assert r.status_code == 200, f"About failed: {r.status_code}"
print("✓ About: 200 OK")

# 3. Packages
r = client.get('/packages/')
assert r.status_code == 200, f"Packages failed: {r.status_code}"
print("✓ Packages: 200 OK")

# 4. Booking Form GET
r = client.get('/booking/')
assert r.status_code == 200, f"Booking GET failed: {r.status_code}"
print("✓ Booking Form GET: 200 OK")

# 5. Booking POST
pkg = Package.objects.filter(slug='silver').first()
booking_data = {
    'full_name': 'Santosh Shinde',
    'phone': '+91 98765 43210',
    'alt_phone': '9876543211',
    'email': 'santosh@example.com',
    'occasion': 'Wedding_Varat',
    'custom_occasion': '',
    'event_date': '2026-12-15',
    'start_time': '16:00',
    'end_time': '23:00',
    'venue_name': 'Koregaon Mangal Karyalay',
    'address': 'Main Road, Koregaon',
    'landmark': 'Near Bus Stand',
    'taluka_city': 'Koregaon',
    'district': 'Satara',
    'pincode': '415501',
    'crowd_size': '1,000 People',
    'package': pkg.id,
    'selected_addons': 'Heavy Truss Light Overhead Bar, High-Density DMX Smoke & Fog Jet',
    'special_requirements': 'Extra punchy bass required for evening procession'
}
r = client.post('/booking/', booking_data, follow=False)
assert r.status_code == 302, f"Booking POST failed: {r.status_code}"
redirect_url = r['Location']
print(f"✓ Booking POST: Created & Redirected to {redirect_url}")

# 6. Payment Page GET
booking = Booking.objects.filter(full_name='Santosh Shinde').first()
assert booking is not None, "Booking not saved in DB"
r = client.get(f'/booking/{booking.booking_id}/payment/')
assert r.status_code == 200, f"Payment GET failed: {r.status_code}"
print(f"✓ Payment Page GET: 200 OK (Booking ID: {booking.booking_id})")

# 7. Payment Confirmation POST
pay_data = {
    'transaction_utr': 'UPI635281920194',
    'payment_method': 'GooglePay'
}
r = client.post(f'/booking/{booking.booking_id}/payment/', pay_data, follow=False)
assert r.status_code == 302, f"Payment POST failed: {r.status_code}"
print(f"✓ Payment POST: Confirmed & Redirected to {r['Location']}")

# 8. Booking Detail / Gatepass Invoice GET
r = client.get(f'/booking/{booking.booking_id}/')
assert r.status_code == 200, f"Gatepass failed: {r.status_code}"
assert "Santosh Shinde" in r.content.decode('utf-8')
print("✓ Gatepass & Tax Invoice: 200 OK")

# 9. Gallery
r = client.get('/gallery/')
assert r.status_code == 200, f"Gallery failed: {r.status_code}"
print("✓ Gallery: 200 OK")

# 10. Sound Test
r = client.get('/sound-test/')
assert r.status_code == 200, f"Sound Test failed: {r.status_code}"
print("✓ Dolby Sound Test: 200 OK")

# 11. Feedback GET & POST
r = client.get('/feedback/')
assert r.status_code == 200
r = client.post('/feedback/', {
    'name': 'Ganesh Kadam',
    'role_or_mandal': 'Shivneri Mandal',
    'location': 'Satara',
    'occasion': 'Shiv Jayanti Rally',
    'rating': 5,
    'comment': 'Best Dolby sound in Satara district!'
})
assert r.status_code == 302
print("✓ Feedback GET & POST: 200/302 OK")

# 12. Contact GET & POST (matching user screenshot)
r = client.get('/contact/')
assert r.status_code == 200
r = client.post('/contact/', {
    'full_name': 'Amit More',
    'contact_phone': '+91 94220 12345',
    'email_address': 'amit@more.com',
    'tentative_date': '20-01-2027',
    'city_venue': 'Koregaon, Satara',
    'audio_requirements': 'Grand Wedding Reception, 800 crowd, need Gold package'
})
assert r.status_code == 302
inquiry = EventInquiry.objects.filter(full_name='Amit More').first()
assert inquiry is not None, "Inquiry not saved"
print("✓ Contact Page GET & POST: 200/302 OK")

print("\nALL BACKEND & FRONTEND TESTS PASSED SUCCESSFULLY! 🚀")
