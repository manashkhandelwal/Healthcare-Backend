from rest_framework import serializers
from .models import Doctor


class DoctorSerializer(serializers.ModelSerializer):

    full_name = serializers.ReadOnlyField()
    specialization_display = serializers.CharField(
        source='get_specialization_display', read_only=True
    )
    created_by = serializers.StringRelatedField(read_only=True)

    class Meta:
        model = Doctor
        fields = (
            'id',
            'created_by',
            'first_name',
            'last_name',
            'full_name',
            'email',
            'phone',
            'specialization',
            'specialization_display',
            'license_number',
            'years_of_experience',
            'hospital_affiliation',
            'consultation_fee',
            'bio',
            'is_available',
            'created_at',
            'updated_at',
        )
        read_only_fields = ('id', 'created_by', 'full_name', 'specialization_display', 'created_at', 'updated_at')

    def validate_license_number(self, value):
        """Ensure license number is unique (excluding current instance on update)."""
        instance = getattr(self, 'instance', None)
        qs = Doctor.objects.filter(license_number=value)
        if instance:
            qs = qs.exclude(pk=instance.pk)
        if qs.exists():
            raise serializers.ValidationError("A doctor with this license number already exists.")
        return value

    def validate_years_of_experience(self, value):
        if value < 0 or value > 80:
            raise serializers.ValidationError("Years of experience must be between 0 and 80.")
        return value


class DoctorListSerializer(serializers.ModelSerializer):
    """Lightweight serializer for list views."""

    full_name = serializers.ReadOnlyField()
    specialization_display = serializers.CharField(
        source='get_specialization_display', read_only=True
    )

    class Meta:
        model = Doctor
        fields = (
            'id',
            'full_name',
            'email',
            'phone',
            'specialization',
            'specialization_display',
            'hospital_affiliation',
            'is_available',
            'years_of_experience',
        )
