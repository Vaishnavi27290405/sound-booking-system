from django.urls import path
from . import views

urlpatterns = [
    path('', views.home_view, name='home'),
    path('about/', views.about_view, name='about'),
    path('packages/', views.packages_view, name='packages'),
    path('booking/', views.booking_view, name='booking'),
    path('booking/<str:booking_id>/payment/', views.booking_payment_view, name='booking_payment'),
    path('booking/<str:booking_id>/', views.booking_detail_view, name='booking_detail'),
    path('gallery/', views.gallery_view, name='gallery'),
    path('sound-test/', views.dolby_test_view, name='sound_test'),
    path('feedback/', views.feedback_view, name='feedback'),
    path('contact/', views.contact_view, name='contact'),
    path('my-bookings/', views.my_bookings_view, name='my_bookings'),
    path('register/', views.register_view, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
]
