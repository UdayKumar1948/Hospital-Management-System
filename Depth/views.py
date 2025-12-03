from django.shortcuts import render,redirect, HttpResponse ,get_object_or_404
from django.contrib.auth.models import User
from .models import Department
from .forms import AppointmentForm,ContactForm
from django.contrib import messages   
from django.contrib.auth.decorators import login_required
from django.contrib.auth import authenticate, login
from django.contrib.admin.views.decorators import staff_member_required
from .models import Doctor, Patient, Appointment, Contact, Department
from django.contrib.auth import authenticate, login
 
def home(request):
    doctors = Doctor.objects.all()   # DB se saare doctors ko home .html par bhej dega .
    return render(request, 'Depth/home.html', {'doctors': doctors}) 
 
def doctor_list(request):
    doctors = Doctor.objects.all()
    return render(request, "Depth/doctor.html", {"doctors": doctors})

def payment(request):
    return render(request, 'Depth/payment.html')

 

def service(request):
     
    return render(request, 'Depth/Service.html')
@login_required
def dashboard(request):
    try:
        patient = Patient.objects.get(user=request.user)   # current logged-in patient
        appointments = Appointment.objects.filter(patient=patient).order_by('-date', '-time')
    except Patient.DoesNotExist:
        appointments = []

    return render(request, "Depth/dashboard.html", {"appointments": appointments})
 

def contact(request):
    if request.method == "POST":
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()   # Data DB me save ho jayega
            return redirect("Depth:thank_you")  # Thank You page
    else:
        form = ContactForm()
    return render(request, "Depth/contact.html", {"form": form})



def thank_you(request):
    return render(request, "Depth/thank_you.html")

    
from django.shortcuts import render

def booknow(request):
    return render(request, 'Depth/appointment.html')

def logout(request):
    return redirect('Depth:home')  # Redirect to your home page after logout

def logout_page(request):
    return render(request, 'Depth/logout.html')


@login_required
def appointment(request):
    if request.method == "POST":
        form = AppointmentForm(request.POST)
        if form.is_valid():
            patient_name = form.cleaned_data['patient_name']
            
            # Check if patient exists
            try:
                patient = Patient.objects.get(user__username=patient_name)
            except Patient.DoesNotExist:
                messages.error(request, "⚠ Please register first to book an appointment.")
                return redirect('Depth:patient')  # patient.html page
            
            appointment = form.save(commit=False)
            appointment.patient = patient
            appointment.save()
            return redirect('Depth:payment')
    else:
        form = AppointmentForm()
    
    return render(request, 'Depth/appointment.html', {'form': form})
  
def patient(request):
    if request.method == "POST":
        
        #  REGISTRATION LOGIC 
        if "register" in request.POST:
            username = request.POST.get("username")
            email = request.POST.get("email")
            password = request.POST.get("password")
            confirm_password = request.POST.get("confirm_password")
            contact_number = request.POST.get("contact_number")
            age = request.POST.get("age")
            gender = request.POST.get("gender")
            address = request.POST.get("address")

            # Password match check
            if password != confirm_password:
                messages.error(request, "Passwords do not match!")
                return redirect("Depth:patient")

            # Check if username exists
            if User.objects.filter(username=username).exists():
                messages.error(request, "Username already taken!")
                return redirect("Depth:patient")

            # Create user
            user = User.objects.create_user(username=username, email=email, password=password)
            user.first_name = username
            user.save()

            # Create patient profile
            patient = Patient.objects.create(
                user=user,
                contact_number=contact_number,
                age=int(age) if age else None,
                gender=gender,
                address=address
            )
            
            #  Success message
            messages.success(request, "Registration successful! Please Login now.")
            
            #  Redirect to Login Page
            return redirect("Depth:patient") 


        # LOGIN LOGIC (Redirect) 
        elif "login" in request.POST:
            username = request.POST.get("username")
            password = request.POST.get("password")
            user = authenticate(request, username=username, password=password)

            if user:
                login(request, user) # Yahan login karna zaroori hai
                
                #   CHECK: Admin vs Normal User
                if user.is_superuser or user.is_staff:
                    # Agar Admin hai to Dashboard par bhejo
                    return redirect("Depth:admin_dashboard") 
                else:
                    # Agar Patient hai to Home par bhejo
                    return redirect("Depth:home") 
            else:
                messages.error(request, "Invalid username or password!")
                return redirect("Depth:patient")

    return render(request, "Depth/patient.html")
 
def department(request):
    departments = Department.objects.all()   
    return render(request, 'Depth/department.html', {'departments': departments})


@login_required
def profile(request):
    try:
        current_patient = Patient.objects.get(user=request.user)
    except Patient.DoesNotExist:
        current_patient = None
    
    return render(request, 'Depth/profile.html', {'patient': current_patient})


# Sirf Admin (Staff) hi ise dekh payega
@staff_member_required(login_url='Depth:patient') 
def admin_dashboard(request):
    #  Counts  
    total_doctors = Doctor.objects.count()
    total_patients = Patient.objects.count()
    total_appointments = Appointment.objects.count()
    pending_appointments = Appointment.objects.filter(status='pending').count()
    total_departments = Department.objects.count()

    # 2. Recent Data (5 entries)
    recent_appointments = Appointment.objects.all().order_by('-date', '-time')[:5]
    recent_contacts = Contact.objects.all().order_by('-created_at')[:5]

    context = {
        'total_doctors': total_doctors,
        'total_patients': total_patients,
        'total_appointments': total_appointments,
        'pending_appointments': pending_appointments,
        'total_departments': total_departments,
        'recent_appointments': recent_appointments,
        'recent_contacts': recent_contacts,
    }
    return render(request, 'Depth/admin_dashboard.html', context)