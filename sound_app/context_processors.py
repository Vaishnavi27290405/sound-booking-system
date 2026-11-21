from .models import SoundProfile

def global_sound_info(request):
    profile = SoundProfile.objects.first()
    if not profile:
        profile = SoundProfile(
            brand_name="CHINTAMANI SOUND",
            marathi_name="चिंतामणी साऊंड",
            sub_title="LLOYD LEE SERIES • DOLBY SOUND SYSTEMS",
            owner_name="Harshal Mane",
            primary_phone="+91 91751 36546",
            secondary_phone="+91 75593 80727",
            whatsapp_number="+91 91751 36546",
            email="bookings@chintamanisound.in",
            instagram_handle="@chintamani_soundsatara",
            instagram_url="https://www.instagram.com/chintamani_soundsatara/",
            upi_id="9175136546-2@ybl",
            address="At Post Lhasurne, Taluka Koregaon, Dist. Satara 415501",
            region="Lhasurne, Koregaon — Satara, Maharashtra",
            coordinates="17.7011° N, 74.1795° E",
            about_text="Official live concert sound, high-excursion horn subwoofers, line arrays, and digital console acoustics for grand weddings, Gavdev Sohala, Varat, and Ganpati/Durga Devi festivals across Maharashtra."
        )
    return {
        'SOUND_INFO': profile,
        'APP_NAME': 'Chintamani Sound',
        'CURRENT_YEAR': 2026,
    }
