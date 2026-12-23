import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'chintamani_web.settings')
django.setup()

from django.contrib.auth.models import User
from sound_app.models import SoundProfile, Package, GalleryItem, CustomerReview

print("Seeding initial data for Chintamani Sound in English...")

# 1. Superuser
if not User.objects.filter(username='admin').exists():
    # A hosted database never gets the published demo password; set ADMIN_PASSWORD instead.
    admin_password = os.environ.get('ADMIN_PASSWORD') or (None if os.environ.get('DATABASE_URL') else 'admin123')
    User.objects.create_superuser('admin', 'harshal@chintamanisound.in', admin_password)
    print("Created superuser: admin")

# Demo client user
if not os.environ.get('DATABASE_URL') and not User.objects.filter(username='client').exists():
    user = User.objects.create_user('client', 'client@example.com', 'client123')
    user.first_name = "Sagar"
    user.last_name = "Patil"
    user.save()
    print("Created demo user: client / client123")

# 2. SoundProfile
profile, created = SoundProfile.objects.get_or_create(id=1)
profile.brand_name = "CHINTAMANI SOUND"
profile.sub_title = "LLOYD LEE SERIES • DOLBY SOUND SYSTEMS"
profile.owner_name = "Harshal Mane"
profile.primary_phone = "+91 91751 36546"
profile.secondary_phone = "+91 75593 80727"
profile.whatsapp_number = "+91 91751 36546"
profile.email = "bookings@chintamanisound.in"
profile.instagram_handle = "@chintamani_soundsatara"
profile.instagram_url = "https://www.instagram.com/chintamani_soundsatara/"
profile.upi_id = "9175136546-2@ybl"
profile.address = "At Post Lhasurne, Taluka Koregaon, Dist. Satara 415501"
profile.region = "Lhasurne, Koregaon — Satara, Maharashtra"
profile.coordinates = "17.7011° N, 74.1795° E"
profile.about_text = (
    "Official live concert sound, high-excursion horn subwoofers, line arrays, and digital console "
    "acoustics for grand weddings, royal processions, and landmark festivals across Maharashtra."
)
profile.save()
print("Saved SoundProfile.")

# 3. Packages
packages_data = [
    {
        "name": "Simple Package",
        "slug": "simple",
        "power_rating": "3,500W - 5,000W",
        "tagline": "Compact Dolby acoustic punch for Intimate Haldi, Birthday & Small Stages",
        "base_price": 15000.00,
        "advance_amount": 2500.00,
        "badge": "Budget Friendly",
        "icon": "bi-speaker",
        "order": 1,
        "description": "Designed for private ceremonies, haldi nights, indoor banquet celebrations, and intimate musical evenings where clarity and rich vocal tone are paramount.",
        "features": (
            "2x High-Performance Dual Mid-High Horn Tops\n"
            "2x Single 18-inch High-Punch Dolby Subwoofers\n"
            "1x Digital Studio Mixing Console & Feedback Suppressor\n"
            "2x Professional UHF Wireless Cordless Handheld Microphones\n"
            "High-grade Stage Cabling & Surge Protected Power Distribution\n"
            "1x Dedicated Senior Sound Technician & Operator\n"
            "Complimentary Transportation up to 20 km from Lhasurne, Koregaon"
        )
    },
    {
        "name": "Silver Package",
        "slug": "silver",
        "power_rating": "9,000W - 12,000W",
        "tagline": "High-Power Dolby Concert Sound for Grand Weddings, Varat & Sangeet",
        "base_price": 35000.00,
        "advance_amount": 5000.00,
        "badge": "★ Most Popular",
        "icon": "bi-soundwave",
        "order": 2,
        "description": "Our most in-demand road-tested package built for grand royal weddings, procession (varat), sangeet, and public gatherings requiring deep chest-thumping bass and long-distance vocal throw.",
        "features": (
            "4x LLOYD LEE Series Precision Line Array Speakers (Long Throw)\n"
            "4x Dual 18-inch Heavy Horn-Loaded Dolby Subwoofers\n"
            "1x 16-Channel Digital Audio Console with Dynamic Equalization\n"
            "4x Professional Wireless Mics + Instrument Inputs for Live Dhol/Tasha\n"
            "Heavy-Duty Overhead Truss Light Bar with 4x High-Speed Sharpy Moving Heads\n"
            "High-Capacity DMX Smoke & Fog Atmosphere Machine\n"
            "2x Sound Master Acoustic Engineers & Rig Setup Crew\n"
            "Complimentary Transport across Koregaon & Satara region"
        )
    },
    {
        "name": "Gold Package",
        "slug": "gold",
        "power_rating": "24,000W+ Monster Dolby Rig",
        "tagline": "Extreme Road-Show & Festival Rig for Ganpati, Shiv Jayanti & Mega Concerts",
        "base_price": 75000.00,
        "advance_amount": 10000.00,
        "badge": "Heavy Bass Beast",
        "icon": "bi-lightning-charge-fill",
        "order": 3,
        "description": "The ultimate live festival beast! Custom-engineered on heavy-duty trailer/truck chassis with shock mounts, dual stacked Lloyd Lee line arrays, thunderous horn subs, high-power sharpies, and stadium-grade acoustics.",
        "features": (
            "8x LLOYD LEE Series Dual Line Array Acoustic Towers\n"
            "8x High-Excursion Horn Subwoofers (24,000W Pure Dolby Chest Thump)\n"
            "Custom Heavy Tractor / Trailer Rig Mounting with Shock-Proof Dampers\n"
            "8x 380W Beam Sharpy Moving Heads + 4x Blinder Matrix\n"
            "Dual High-Density Fog & Smoke Jets + CO2 Stage Blaster Support\n"
            "Full 62.5 kVA Silent DG Generator Backup Connection Integration\n"
            "Master Sound Engineer, Live Frequency Tuner & Dedicated 6-Member Crew\n"
            "Complete Coverage across Maharashtra (Satara, Pune, Kolhapur, Sangli, Solapur)"
        )
    }
]

for p_data in packages_data:
    pkg, _ = Package.objects.update_or_create(
        slug=p_data['slug'],
        defaults=p_data
    )
    print(f"Loaded Package: {pkg.name}")

# 4. Customer Reviews in English
CustomerReview.objects.all().delete()
reviews_data = [
    {
        "name": "Prashant Bhosale",
        "role_or_mandal": "Shree Ganesh Utsav Mandal President",
        "location": "Koregaon, Satara",
        "occasion": "Ganesh Visarjan Procession",
        "rating": 5,
        "comment": "Chintamani Sound's Dolby acoustics are top tier in Satara district! The sub-bass punch during our visarjan procession gave everyone goosebumps. Harshal Mane and his sound crew executed everything flawlessly with zero lag.",
    },
    {
        "name": "Sagar Shinde",
        "role_or_mandal": "Royal Wedding Event Organizer",
        "location": "Satara City",
        "occasion": "Grand Royal Wedding & Varat",
        "rating": 5,
        "comment": "We booked the Silver Package for a 1,200 guest wedding reception and varat. The Lloyd Lee line arrays delivered crisp crystal-clear vocals, and the bass had zero distortion even at peak decibels. Highly recommended in all of Maharashtra!",
    },
    {
        "name": "Akshay Patil",
        "role_or_mandal": "Shiv Jayanti Utsav Committee Head",
        "location": "Karad, Satara",
        "occasion": "Shiv Jayanti Grand Rally",
        "rating": 5,
        "comment": "The 24,000W Gold Monster rig was simply breathtaking. The trailer mounting, moving Sharpy lights, and thunderous bass drops echoed across the entire town. Chintamani Sound is truly unbeatable for mega rallies!",
    },
    {
        "name": "Nitin Ghadge",
        "role_or_mandal": "Village Festival Organizer",
        "location": "Lhasurne, Koregaon",
        "occasion": "Gavdev Fair & Stage DJ Night",
        "rating": 5,
        "comment": "The pride of our hometown! The rig arrived 3 hours early for comprehensive sound checks. Experienced sound engineers, crystal-clear line arrays, and massive crowd engagement. Superb job by Harshal Mane!",
    }
]

for r_data in reviews_data:
    rev = CustomerReview.objects.create(**r_data)
    print(f"Loaded Review: {rev.name}")

print("Seeding in English completed successfully!")
