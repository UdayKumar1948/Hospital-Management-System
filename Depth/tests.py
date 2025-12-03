from django.test import TestCase

# Create your tests here.
from django.test import TestCase, Client
from django.urls import reverse
from django.contrib.auth.models import User
from .models import Doctor, Appointment

class HospitalSystemTest(TestCase):
    
    def setUp(self):
        # Har test se pehle ye chalega
        self.client = Client()
        
        # 1. Ek dummy user banayein (Login check karne ke liye)
        self.user = User.objects.create_user(username='testuser', password='password123')

        # 2. Ek dummy doctor banayein
        self.doctor = Doctor.objects.create(
            name="Dr. Test User",
            specialty="Cardiologist",
            email="test@hospital.com",
            available_days="Monday, Friday"
        )

    def test_homepage_status(self):
        """Test if the homepage loads correctly"""
        # 'Depth:home' use karein taaki namespace error na aaye
        url = reverse('Depth:home') 
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)

    def test_doctor_creation(self):
        """Test if the Doctor model saves data correctly"""
        doctor_count = Doctor.objects.count()
        self.assertEqual(doctor_count, 1)
        
        saved_doctor = Doctor.objects.get(id=self.doctor.id)
        self.assertEqual(saved_doctor.name, "Dr. Test User")
        self.assertEqual(saved_doctor.specialty, "Cardiologist")

    def test_appointment_page_load(self):
        """Test if the appointment booking page opens (Login Required)"""
        
        # STEP 1: Pehle Login karein (Kyunki page protected hai)
        login_success = self.client.login(username='testuser', password='password123')
        self.assertTrue(login_success) # Confirm karein ki login ho gaya
        
        # STEP 2: Ab page access karein
        url = reverse('Depth:appointment') # Namespace zaroori hai
        response = self.client.get(url)
        
        # Ab 200 aana chahiye
        self.assertEqual(response.status_code, 200)

    def test_appointment_redirect_if_not_logged_in(self):
        """Check karein ki bina login ke banda Login page par ja raha hai ya nahi"""
        self.client.logout() # Logout karein
        url = reverse('Depth:appointment')
        response = self.client.get(url)
        
        # 302 ka matlab Redirect hota hai
        self.assertEqual(response.status_code, 302) 

    def test_invalid_url(self):
        """Test that a non-existent page returns 404"""
        response = self.client.get('/this-page-does-not-exist/')
        self.assertEqual(response.status_code, 404)