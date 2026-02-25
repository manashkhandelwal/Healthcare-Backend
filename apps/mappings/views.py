from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from apps.patients.models import Patient
from .models import PatientDoctorMapping
from .serializers import (
    MappingCreateSerializer,
    MappingDetailSerializer,
    PatientDoctorListSerializer,
)


class MappingListCreateView(APIView):
    """
    POST /api/mappings/ — Assign a doctor to a patient.
    GET  /api/mappings/ — Retrieve all patient-doctor mappings.
    """

    permission_classes = [IsAuthenticated]

    def get(self, request):
        mappings = PatientDoctorMapping.objects.select_related(
            'patient', 'doctor', 'assigned_by'
        )
        serializer = MappingDetailSerializer(mappings, many=True)
        return Response(
            {
                "success": True,
                "count": mappings.count(),
                "data": serializer.data,
            },
            status=status.HTTP_200_OK,
        )

    def post(self, request):
        serializer = MappingCreateSerializer(data=request.data)
        if serializer.is_valid():
            mapping = serializer.save(assigned_by=request.user)
            # Return detailed representation
            detail = MappingDetailSerializer(mapping)
            return Response(
                {
                    "success": True,
                    "message": "Doctor assigned to patient successfully.",
                    "data": detail.data,
                },
                status=status.HTTP_201_CREATED,
            )
        return Response(
            {"success": False, "errors": serializer.errors},
            status=status.HTTP_400_BAD_REQUEST,
        )


class PatientDoctorListView(APIView):
    """
    GET /api/mappings/<patient_id>/ — Get all doctors assigned to a specific patient.
    """

    permission_classes = [IsAuthenticated]

    def get(self, request, patient_id):
        # Verify the patient exists
        try:
            patient = Patient.objects.get(pk=patient_id)
        except Patient.DoesNotExist:
            return Response(
                {"success": False, "message": "Patient not found."},
                status=status.HTTP_404_NOT_FOUND,
            )

        mappings = PatientDoctorMapping.objects.filter(
            patient=patient
        ).select_related('doctor', 'assigned_by')

        serializer = PatientDoctorListSerializer(mappings, many=True)
        return Response(
            {
                "success": True,
                "patient": patient.full_name,
                "count": mappings.count(),
                "data": serializer.data,
            },
            status=status.HTTP_200_OK,
        )


class MappingDeleteView(APIView):
    """
    DELETE /api/mappings/<id>/ — Remove a doctor from a patient.
    """

    permission_classes = [IsAuthenticated]

    def delete(self, request, pk):
        try:
            mapping = PatientDoctorMapping.objects.get(pk=pk)
        except PatientDoctorMapping.DoesNotExist:
            return Response(
                {"success": False, "message": "Mapping not found."},
                status=status.HTTP_404_NOT_FOUND,
            )
        mapping.delete()
        return Response(
            {"success": True, "message": "Doctor removed from patient successfully."},
            status=status.HTTP_200_OK,
        )
