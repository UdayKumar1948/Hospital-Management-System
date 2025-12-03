from django import forms
from .models import  Doctor, Appointment, Service,Contact # or whatever model files you use
from django.contrib.auth.models import User
from .models import Patient# or whatever model files you use
 
class AppointmentForm(forms.ModelForm):
    patient_name = forms.CharField(
        max_length=150,
        label="Patient Name",
        required=True,
        widget=forms.TextInput(attrs={'placeholder': 'Enter your registered username'}),
    
    )
    doctor = forms.ModelChoiceField(
        queryset=Doctor.objects.all(),
        empty_label="Select Doctor",
        label="Choose Doctor"
    )

    class Meta:
        model = Appointment
        fields = ['patient_name', 'doctor', 'date', 'time', 'reason']
        widgets = {
            'date': forms.DateInput(attrs={'type': 'date'}),
            'time': forms.TimeInput(attrs={'type': 'time'}),
            'reason': forms.Textarea(attrs={'rows': 4}),
        }

 

class SignUpForm(forms.ModelForm):
    username = forms.CharField(max_length=100)
    email = forms.EmailField()
    password = forms.CharField(widget=forms.PasswordInput)
    confirm_password = forms.CharField(widget=forms.PasswordInput)

    class Meta:
        model = Patient
        fields = ["contact_number", "age", "gender", "address"]

    def clean(self):
        cleaned_data = super().clean()
        password = cleaned_data.get("password")
        confirm_password = cleaned_data.get("confirm_password")

        if password and confirm_password and password != confirm_password:
            raise forms.ValidationError("Passwords do not match.")
        return cleaned_data

    def save(self, commit=True):
        # User create karo
        user = User.objects.create_user(
            username=self.cleaned_data["username"],
            email=self.cleaned_data["email"],
            password=self.cleaned_data["password"],
        )

        # Patient create karo aur User link karo
        patient = super().save(commit=False)
        patient.user = user
        if commit:
            patient.save()
        return patient


class ContactForm(forms.ModelForm):
    class Meta:
        model = Contact
        fields = ['name', 'fathers_name', 'phone', 'email', 'address', 'message']
