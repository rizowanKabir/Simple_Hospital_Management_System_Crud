from django.contrib import admin
from django.urls import path
from .import views

urlpatterns = [
    #path('admin/', admin.site.urls),
    path('', views.home_page, name='home_page'),
    path('doctor_page/', views.doctor_page, name='doctor_page'),
    path('patient_page/', views.patient_page, name='patient_page'),
    path('appointment_page/', views.appointment_page, name='appointment_page'),
    path('department_page/', views.department_page, name='department_page'),
]