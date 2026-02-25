from rest_framework import serializers

from apps.doctors.serializers import DoctorListSerializer
from apps.patients.serializers import PatientListSerializer
from .models import PatientDoctorMapping


class MappingCreateSerializer(serializers.ModelSerializer):
    """Serializer for creating a patient-doctor mapping."""

    class Meta:
        model = PatientDoctorMapping
        fields = ('id', 'patient', 'doctor', 'notes', 'assigned_at')
        read_only_fields = ('id', 'assigned_at')

    def validate(self, attrs):
        patient = attrs.get('patient')
        doctor = attrs.get('doctor')

        # Check if mapping already exists
        if PatientDoctorMapping.objects.filter(patient=patient, doctor=doctor).exists():
            raise serializers.ValidationError(
                "This doctor is already assigned to this patient."
            )
        return attrs


class MappingDetailSerializer(serializers.ModelSerializer):
    """Detailed serializer with nested patient and doctor info."""

    patient = PatientListSerializer(read_only=True)
    doctor = DoctorListSerializer(read_only=True)
    assigned_by = serializers.StringRelatedField(read_only=True)

    class Meta:
        model = PatientDoctorMapping
        fields = ('id', 'patient', 'doctor', 'assigned_by', 'notes', 'assigned_at', 'updated_at')
        read_only_fields = ('id', 'patient', 'doctor', 'assigned_by', 'assigned_at', 'updated_at')


class PatientDoctorListSerializer(serializers.ModelSerializer):
    """Serializer to list all doctors for a specific patient."""

    doctor = DoctorListSerializer(read_only=True)
    assigned_by = serializers.StringRelatedField(read_only=True)

    class Meta:
        model = PatientDoctorMapping
        fields = ('id', 'doctor', 'assigned_by', 'notes', 'assigned_at')
