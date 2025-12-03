from django.contrib import admin
from .models import Doctor, Service, Patient, Appointment, Contact, Department

# 1. Doctor Admin
@admin.register(Doctor)
class DoctorAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'specialty', 'email', 'available_days')
    list_display_links = ('id',)
    list_editable = ('specialty', 'email', 'available_days') 
    search_fields = ('name', 'specialty')
    list_filter = ('specialty',)

# 2. Service Admin
@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ("name", "description")
    search_fields = ('name',)
    list_editable = ("description",)

# 3. Patient Admin
@admin.register(Patient)
class PatientAdmin(admin.ModelAdmin):
    list_display = ("user", "contact_number", "age", "gender", "address")
    search_fields = ('user__username', 'contact_number')
    list_filter = ('gender',)
    list_editable = ("contact_number", "age", "gender", "address")

# 4. Appointment Admin
@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    # 'id' add kiya taaki 'patient_name' pe click na karna pade, ID pe click karein
    list_display = ("id", "patient_name", "doctor_name", "date", "time", "status", "location")
    list_display_links = ("id", "patient_name") # Link kis par click karne se khulega
    
    list_filter = ('status', 'date')
    search_fields = ('patient_name', 'doctor_name')
    list_editable = ('status', 'date', 'time', 'location')

# 5. Contact Admin
@admin.register(Contact)
class ContactAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'phone', 'created_at')
    search_fields = ('name', 'email', 'message')
    list_filter = ('created_at',)
    list_editable = ('phone',)

# 6. Department Admin
@admin.register(Department)
class DepartmentAdmin(admin.ModelAdmin):
    list_display = ('name', 'head', 'contact_number', 'location')
    search_fields = ('name', 'head')
    list_editable = ('head', 'contact_number', 'location')