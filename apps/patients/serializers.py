from rest_framework import serializers
from .models import Patient


class PatientSerializer(serializers.ModelSerializer):
    """Serializer for Patient model."""

    full_name = serializers.ReadOnlyField()
    created_by = serializers.StringRelatedField(read_only=True)

    class Meta:
        model = Patient
        fields = (
            'id',
            'created_by',
            'first_name',
            'last_name',
            'full_name',
            'email',
            'phone',
            'date_of_birth',
            'gender',
            'blood_group',
            'address',
            'city',
            'state',
            'country',
            'medical_history',
            'allergies',
            'emergency_contact_name',
            'emergency_contact_phone',
            'created_at',
            'updated_at',
        )
        read_only_fields = ('id', 'created_by', 'full_name', 'created_at', 'updated_at')

    def validate_date_of_birth(self, value):
        from datetime import date
        if value >= date.today():
            raise serializers.ValidationError("Date of birth must be in the past.")
        return value

    def validate_phone(self, value):
        if value:
            cleaned = ''.join(filter(str.isdigit, value))
            if len(cleaned) < 7 or len(cleaned) > 15:
                raise serializers.ValidationError(
                    "Phone number must be between 7 and 15 digits."
                )
        return value


class PatientListSerializer(serializers.ModelSerializer):
    """Lightweight serializer for list views."""

    full_name = serializers.ReadOnlyField()

    class Meta:
        model = Patient
        fields = (
            'id',
            'full_name',
            'email',
            'phone',
            'date_of_birth',
            'gender',
            'blood_group',
            'created_at',
        )
