from django.contrib import admin
from .models import Doctor, Patient, Appointment, MedicalRecord
admin.site.register(Doctor)
@admin.register(Patient)
class PatientAdmin(admin.ModelAdmin):
    list_display = ('name', 'age', 'gender', 'phone', 'email', 'date_registered')    
admin.site.register(Appointment)
admin.site.register(MedicalRecord)
# Register your models here.
