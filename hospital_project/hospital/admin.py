from django.contrib import admin
from .models import DepartmentModel,DoctorModel,PatientModel,AppointmentModel

# Register your models here.

admin.site.register([DepartmentModel,DoctorModel,PatientModel,AppointmentModel])
