from django.contrib import admin
from .models import PatientDoctorMapping


@admin.register(PatientDoctorMapping)
class PatientDoctorMappingAdmin(admin.ModelAdmin):
    list_display = ('patient', 'doctor', 'assigned_by', 'assigned_at')
    list_filter = ('assigned_at', 'doctor__specialization')
    search_fields = ('patient__first_name', 'patient__last_name', 'doctor__first_name', 'doctor__last_name')
    readonly_fields = ('assigned_at', 'updated_at')
    raw_id_fields = ('patient', 'doctor', 'assigned_by')
