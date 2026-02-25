from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import Patient
from .serializers import PatientSerializer, PatientListSerializer


class PatientListCreateView(APIView):
    """
    GET  /api/patients/ — List all patients created by the authenticated user.
    POST /api/patients/ — Create a new patient record.
    """

    permission_classes = [IsAuthenticated]

    def get(self, request):
        patients = Patient.objects.filter(created_by=request.user).select_related('created_by')
        serializer = PatientListSerializer(patients, many=True)
        return Response(
            {
                "success": True,
                "count": patients.count(),
                "data": serializer.data,
            },
            status=status.HTTP_200_OK,
        )

    def post(self, request):
        serializer = PatientSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save(created_by=request.user)
            return Response(
                {
                    "success": True,
                    "message": "Patient created successfully.",
                    "data": serializer.data,
                },
                status=status.HTTP_201_CREATED,
            )
        return Response(
            {"success": False, "errors": serializer.errors},
            status=status.HTTP_400_BAD_REQUEST,
        )


class PatientDetailView(APIView):
    """
    GET    /api/patients/<id>/ — Retrieve a specific patient.
    PUT    /api/patients/<id>/ — Update a specific patient.
    DELETE /api/patients/<id>/ — Delete a specific patient.
    """

    permission_classes = [IsAuthenticated]

    def get_object(self, pk, user):
        try:
            return Patient.objects.get(pk=pk, created_by=user)
        except Patient.DoesNotExist:
            return None

    def get(self, request, pk):
        patient = self.get_object(pk, request.user)
        if not patient:
            return Response(
                {"success": False, "message": "Patient not found."},
                status=status.HTTP_404_NOT_FOUND,
            )
        serializer = PatientSerializer(patient)
        return Response(
            {"success": True, "data": serializer.data},
            status=status.HTTP_200_OK,
        )

    def put(self, request, pk):
        patient = self.get_object(pk, request.user)
        if not patient:
            return Response(
                {"success": False, "message": "Patient not found."},
                status=status.HTTP_404_NOT_FOUND,
            )
        serializer = PatientSerializer(patient, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(
                {
                    "success": True,
                    "message": "Patient updated successfully.",
                    "data": serializer.data,
                },
                status=status.HTTP_200_OK,
            )
        return Response(
            {"success": False, "errors": serializer.errors},
            status=status.HTTP_400_BAD_REQUEST,
        )

    def delete(self, request, pk):
        patient = self.get_object(pk, request.user)
        if not patient:
            return Response(
                {"success": False, "message": "Patient not found."},
                status=status.HTTP_404_NOT_FOUND,
            )
        patient.delete()
        return Response(
            {"success": True, "message": "Patient deleted successfully."},
            status=status.HTTP_200_OK,
        )
