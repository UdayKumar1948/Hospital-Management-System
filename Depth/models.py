from django.db import models
from django.contrib.auth.models import User
from django.utils.text import slugify

class Doctor(models.Model):
    name = models.CharField(max_length=100)
    specialty = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    available_days = models.CharField(max_length=200, help_text="Example: Monday, Wednesday, Friday")
    photo = models.ImageField(upload_to='doctor_photos/', blank=True, null=True)

    def __str__(self):
        return self.name

class Service(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()

    def __str__(self):
        return self.name

class Patient(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    contact_number = models.CharField(max_length=15, blank=True, null=True)
    age = models.IntegerField(blank=True, null=True)
    gender = models.CharField(max_length=10, blank=True, null=True)
    address = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.user.username
    
class Appointment(models.Model):
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE, null=True, blank=True)
    doctor = models.ForeignKey(Doctor, on_delete=models.CASCADE)

    patient_name = models.CharField(max_length=100, blank=True)
    doctor_name = models.CharField(max_length=100, blank=True)

    date = models.DateField()
    time = models.TimeField()
    reason = models.TextField(blank=True, null=True)

    STATUS_CHOICES = [
        ("confirmed_paid", "Appointment Confirmed & Payment Done!"),
        ("pending", "Pending"),
    ]
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="pending")
    location = models.CharField(max_length=200, default="Hospital Main Branch")

    def save(self, *args, **kwargs):
        #  patient linked hai to naam uthao
        if self.patient and self.patient.user:
            fname = self.patient.user.first_name or ""
            lname = self.patient.user.last_name or ""
            full_name = f"{fname} {lname}".strip()
            self.patient_name = full_name if full_name else self.patient.user.username

        # doctor linked hai to naam uthao
        if self.doctor:
            self.doctor_name = self.doctor.name

        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.patient_name} → {self.doctor_name} ({self.date})"

class Contact(models.Model):
    name = models.CharField(max_length=100)
    fathers_name = models.CharField(max_length=100)
    phone = models.CharField(max_length=15)
    email = models.EmailField()
    address = models.CharField(max_length=255)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} - {self.phone}"
 
#  Department Model (Corrected)
class Department(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()
    image = models.ImageField(upload_to='departments/', blank=True, null=True)
    
  
    head = models.CharField(max_length=100, default="Unknown")
    contact_number = models.CharField(max_length=20, default="0000000000")
    location = models.CharField(max_length=200, default="Main Building")
    
    timings = models.CharField(max_length=100)
    facilities = models.TextField(blank=True, null=True)
    slug = models.SlugField(unique=True, blank=True)

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name