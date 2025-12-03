from django.contrib import admin
from django.urls import path
from django.contrib.auth import views as auth_views # Logout ke liye best hai
from Depth import views

app_name = 'Depth'

urlpatterns = [
    # --- Home & Main Pages ---
    path('', views.home, name='home'),
    path('contact/', views.contact, name='contact'),
    path('services/', views.service, name='services'),
    path('department/', views.department, name='department'),

    # --- Doctors & Booking ---
    path('doctor/', views.doctor_list, name='doctor'),
    path('appointment/', views.appointment, name='appointment'),
    path('booknow/', views.booknow, name='booknow'),

    # --- Authentication (Login/Register/Logout) ---
    path('patient/', views.patient, name='patient'),  # Login & Register yahi hai
    
    # Logout ke liye yeh standard tareeka use karein (Error nahi aayega)
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),

    # --- User Dashboard & Profile ---
    path('dashboard/', views.dashboard, name='dashboard'),
    path('profile/', views.profile, name='profile'), # ✅ Abhi jo Profile page banaya tha

    # --- Payment ---
    path('payment/', views.payment, name='payment'),
    path("thank-you/", views.thank_you, name="thank_you"),
    
     # only for addmin
    path('custom-dashboard/', views.admin_dashboard, name='admin_dashboard'),
]