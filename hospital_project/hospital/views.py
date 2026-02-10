from django.shortcuts import render,redirect
from .models import *

# Create your views here.

def home_page(request):

    return render(request,'home_page.html')

def doctor_page(request):
    if request.method == 'POST':
        doctor_name = request.POST.get('name')
        specialty = request.POST.get('specialty')
        department_id = request.POST.get('department_id')
        phone = request.POST.get('phone')
        email = request.POST.get('email')

        department_name = DepartmentModel.objects.get(id = department_id)

        data = DoctorModel.objects.create(
            doctor_name = doctor_name,
            specialization = specialty,
            phone = phone,
            department = department_name,
            email = email
        )
        data.save()
        return redirect('doctor_page')
    doctor_data = DoctorModel.objects.all()
    department_data = DepartmentModel.objects.all()
    context_dict = {
        'doctor_data':doctor_data,
        'department_data': department_data
    } 

    return render(request, 'doctor_page.html', context_dict)

def patient_page(request):

    if request.method == 'POST':
        patient_name = request.POST.get('patient_name')
        age = request.POST.get('age')
        gender = request.POST.get('gender')
        phone = request.POST.get('phone')
        address = request.POST.get('address')
        doctor_id = request.POST.get('doctor_id')

        doctor = DoctorModel.objects.get(id=doctor_id)

        PatientModel.objects.create(
            patient_name=patient_name,
            age=age,
            gender=gender,
            phone=phone,
            address=address,
            doctor=doctor
        )

        return redirect('patient_page')

    doctor_data = DoctorModel.objects.all()
    patient_data = PatientModel.objects.all()

    context = {
        'doctor_data': doctor_data,
        'patient_data': patient_data
    } 
    return render(request, 'patient_page.html',context)
def appointment_page(request):

    if request.method == 'POST':
        patient_id = request.POST.get('patient_id')
        doctor_id = request.POST.get('doctor_id')
        appointment_date = request.POST.get('appointment_date')

        patient = PatientModel.objects.get(id=patient_id)
        doctor = DoctorModel.objects.get(id=doctor_id)

        AppointmentModel.objects.create(
            patient=patient,
            doctor=doctor,
            appointment_date=appointment_date
        )

        return redirect('appointment_page')

    patient_data = PatientModel.objects.all()
    doctor_data = DoctorModel.objects.all()
    appointments = AppointmentModel.objects.select_related('patient', 'doctor').all()

    context = {
        'patient_data': patient_data,
        'doctor_data': doctor_data,
        'appointments': appointments,   
    }

    return render(request, 'appointment_page.html', context)


def department_page(request):

    if request.method == 'POST':
        name = request.POST.get('name')
        description = request.POST.get('Description')

        DepartmentModel.objects.create(
            department_name=name,
            department_location=description
        )

        return redirect('department_page')

    department_data = DepartmentModel.objects.all()

    context = {
        'department_data': department_data
    }
    return render(request, 'department_page.html',context)
