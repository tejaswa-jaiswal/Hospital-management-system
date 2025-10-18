from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout 
from django.contrib.auth.models import User
from django.contrib import messages
from django.views.decorators.csrf import csrf_protect

from .models import Doctor, Patient, Appointment, MedicalRecord
# Create your views here.

@csrf_protect
def login_view(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        password = request.POST.get('password')

        if email and password:
            user = authenticate(request, username=email, password=password)
            if user is not None:
                login(request, user)
                messages.success(request, 'Login successful!')
                
                # Check if user is a doctor or patient and redirect accordingly
                try:
                    doctor = Doctor.objects.get(user=user)
                    return redirect('doctor_dashboard')
                except Doctor.DoesNotExist:
                    try:
                        patient = Patient.objects.get(user=user)
                        return redirect('patient_dashboard')
                    except Patient.DoesNotExist:
                        # User exists but is neither doctor nor patient
                        messages.warning(request, 'Your account is not properly configured. Please contact administrator.')
                        return redirect('login')
            else:
                messages.error(request, 'Invalid email or password.')
        else:
            messages.error(request, 'Please fill in all fields.')
    
    return render(request, 'login.html')

def doctor_dashboard(request):
    if not request.user.is_authenticated:
        return redirect('login')
    
    try:
        doctor = Doctor.objects.get(user=request.user)
    except Doctor.DoesNotExist:
        messages.error(request, 'You are not authorized to view this page.')
        return redirect('login')
    
    patients = Patient.objects.filter(doctor=doctor)
    appointments = Appointment.objects.filter(doctor=doctor).order_by('date')
    context = {
        'doctor': doctor,
        'patients': patients,
        'appointments': appointments,
        'total_app' : appointments.count(),
        'total_pat' : patients.count(),
    }
    return render(request, 'doctor.html', context)

def patient_dashboard(request):
    if not request.user.is_authenticated:
        return redirect('login')
    
    try:
        patient = Patient.objects.get(user=request.user)
    except Patient.DoesNotExist:
        messages.error(request, 'You are not authorized to view this page.')
        return redirect('login')
    
    context = {
        'patient': patient,
        'medical_records': MedicalRecord.objects.filter(patient=patient),
        'appointments': Appointment.objects.filter(patient=patient).order_by('date'),
    }
    return render(request, 'patient.html', context)

def add_patient(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        age = request.POST.get('age')
        gender = request.POST.get('gender')
        phone = request.POST.get('phone')   
        email = request.POST.get('email')
        address = request.POST.get('address')
        print(name)
        if name and age and gender and phone and email and address:
            user = User.objects.create_user(
                username=email,
                
                password=phone
                
            )
            doctor = Doctor.objects.get(user=request.user)
            patient = Patient.objects.create(
                
                user=user,
                doctor=doctor,
                name=name,
                age=age,
                gender=gender,
                phone=phone,
                email=email,
                address=address
            )
         
            patient.save()
            messages.success(request, 'Patient added successfully!')
            return redirect('doctor_dashboard')
        else:
            messages.error(request, 'Please fill in all fields.')

    return render(request, 'add_patient.html')