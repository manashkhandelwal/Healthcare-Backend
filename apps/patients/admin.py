from django.contrib import admin
from .models import Patient


@admin.register(Patient)
class PatientAdmin(admin.ModelAdmin):
    list_display = ('full_name', 'email', 'phone', 'gender', 'blood_group', 'created_by', 'created_at')
    list_filter = ('gender', 'blood_group', 'country', 'created_at')
    search_fields = ('first_name', 'last_name', 'email', 'phone')
    readonly_fields = ('created_at', 'updated_at')
    raw_id_fields = ('created_by',)
    ordering = ('-created_at',)
