from django.db import models

# Create your models here.

class DepartmentModel(models.Model):
    department_name = models.CharField(max_length=100, null=True)
    department_location = models.CharField(max_length=100, null=True)

    def __str__(self):
        return self.department_name 

class DoctorModel(models.Model):
    doctor_name = models.CharField(max_length=100, null=True) 
    specialization = models.CharField(max_length=100,null=True)
    phone = models.CharField(max_length=100, null=True)  
    email = models.EmailField(null=True)  
    department = models.ForeignKey(DepartmentModel, max_length=100, null=True, on_delete=models.CASCADE)

    def __str__(self):
        return self.doctor_name+"-"+self.department.department_name

class PatientModel(models.Model):
    patient_name = models.CharField(max_length=100, null=True) 
    age = models.CharField(max_length=100, null=True)
    gender = models.CharField(max_length=20, null=True)  
    phone = models.CharField(max_length=100,null=True)
    address = models.TextField(null=True)
    doctor = models.ForeignKey(DoctorModel, max_length=100, null=True, on_delete=models.CASCADE)

    def __str__(self):
        return self.patient_name or "Unnamed Patient"

class AppointmentModel(models.Model):
    patient = models.ForeignKey(PatientModel,max_length=100,null=True,on_delete=models.CASCADE)
    doctor = models.ForeignKey(DoctorModel, max_length=100, null=True,on_delete=models.CASCADE)  
    appointment_date = models.DateTimeField(null=True)
    status = models.CharField(max_length=100, null=True, default='pending')

    def __str__(self):
        return self.patient.patient_name
