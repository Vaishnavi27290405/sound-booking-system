from django import forms
from django.contrib.auth.models import User
from .models import Booking, EventInquiry, CustomerReview

class BookingForm(forms.ModelForm):
    class Meta:
        model = Booking
        fields = [
            'full_name', 'phone', 'alt_phone', 'email',
            'occasion', 'custom_occasion', 'event_date', 'start_time', 'end_time',
            'venue_name', 'address', 'landmark', 'taluka_city', 'district', 'pincode',
            'crowd_size', 'package', 'selected_addons', 'special_requirements'
        ]
        widgets = {
            'full_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g. Sagar Patil / Event Organizer', 'required': 'required'}),
            'phone': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g. +91 91751 36546', 'required': 'required'}),
            'alt_phone': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Alternative Mobile No.'}),
            'email': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'name@example.com'}),
            'occasion': forms.Select(attrs={'class': 'form-select', 'required': 'required', 'id': 'id_occasion'}),
            'custom_occasion': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Specify custom occasion if not in list'}),
            'event_date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date', 'required': 'required'}),
            'start_time': forms.TimeInput(attrs={'class': 'form-control', 'type': 'time'}),
            'end_time': forms.TimeInput(attrs={'class': 'form-control', 'type': 'time'}),
            'venue_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Hall / Ground / Mandap Name', 'required': 'required'}),
            'address': forms.Textarea(attrs={'class': 'form-control', 'rows': 2, 'placeholder': 'Detailed location & street address', 'required': 'required'}),
            'landmark': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nearby landmark or chowk'}),
            'taluka_city': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g. Koregaon / Satara / Karad / Wai', 'required': 'required'}),
            'district': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Satara'}),
            'pincode': forms.TextInput(attrs={'class': 'form-control', 'placeholder': '415501'}),
            'crowd_size': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g. 500 - 1,000 attendees'}),
            'package': forms.Select(attrs={'class': 'form-select', 'required': 'required', 'id': 'id_package_select'}),
            'selected_addons': forms.HiddenInput(attrs={'id': 'id_selected_addons'}),
            'special_requirements': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Describe extra bass, generator requirements, live instruments, or specific schedule...'}),
        }


class PaymentConfirmationForm(forms.ModelForm):
    class Meta:
        model = Booking
        fields = ['transaction_utr', 'payment_method', 'payment_screenshot']
        widgets = {
            'transaction_utr': forms.TextInput(attrs={'class': 'form-control form-control-lg', 'placeholder': '12-digit UPI UTR / Reference Number', 'required': 'required'}),
            'payment_method': forms.Select(attrs={'class': 'form-select form-select-lg'}),
            'payment_screenshot': forms.FileInput(attrs={'class': 'form-control'}),
        }


class EventInquiryForm(forms.ModelForm):
    class Meta:
        model = EventInquiry
        fields = ['full_name', 'contact_phone', 'email_address', 'tentative_date', 'city_venue', 'audio_requirements']
        widgets = {
            'full_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g. Sagar Patil / Event Organizer', 'required': 'required'}),
            'contact_phone': forms.TextInput(attrs={'class': 'form-control', 'placeholder': '+91 91751 36546', 'required': 'required'}),
            'email_address': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'e.g. yourname@mail.com', 'required': 'required'}),
            'tentative_date': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'dd-mm-yyyy / Festival Date', 'required': 'required'}),
            'city_venue': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Satara / Pune / Koregaon', 'required': 'required'}),
            'audio_requirements': forms.Textarea(attrs={'class': 'form-control', 'rows': 4, 'placeholder': 'Tell us about your event (Birthday, Gavdev Sohala, Varat, Ganpati Festival, DJ Night), crowd size & venue...', 'required': 'required'}),
        }


class CustomerReviewForm(forms.ModelForm):
    class Meta:
        model = CustomerReview
        fields = ['name', 'role_or_mandal', 'location', 'occasion', 'rating', 'comment']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Your Full Name', 'required': 'required'}),
            'role_or_mandal': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g. Mandal Head / Event Organizer / Groom'}),
            'location': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'City / Village (e.g. Koregaon, Satara)'}),
            'occasion': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Event (e.g. Grand Wedding, Ganpati Miravnuk)'}),
            'rating': forms.Select(choices=[(5, '★★★★★ (5 Stars - Legendary Dolby Bass)'), (4, '★★★★☆ (4 Stars - Great Sound)'), (3, '★★★☆☆ (3 Stars - Good)'), (2, '★★☆☆☆ (2 Stars - Fair)'), (1, '★☆☆☆☆ (1 Star - Poor)')], attrs={'class': 'form-select'}),
            'comment': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Share your experience with Chintamani Sound...', 'required': 'required'}),
        }


class RegisterForm(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput(attrs={'class': 'form-control', 'placeholder': 'Choose Password', 'required': 'required'}))
    confirm_password = forms.CharField(widget=forms.PasswordInput(attrs={'class': 'form-control', 'placeholder': 'Confirm Password', 'required': 'required'}))
    phone = forms.CharField(required=False, widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Mobile Number'}))

    class Meta:
        model = User
        fields = ['username', 'first_name', 'last_name', 'email']
        widgets = {
            'username': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Choose Username', 'required': 'required'}),
            'first_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'First Name', 'required': 'required'}),
            'last_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Last Name', 'required': 'required'}),
            'email': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'Email Address', 'required': 'required'}),
        }

    def clean(self):
        cleaned_data = super().clean()
        p1 = cleaned_data.get('password')
        p2 = cleaned_data.get('confirm_password')
        if p1 and p2 and p1 != p2:
            self.add_error('confirm_password', 'Passwords do not match.')
        return cleaned_data
