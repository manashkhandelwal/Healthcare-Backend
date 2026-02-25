from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import Doctor
from .serializers import DoctorSerializer, DoctorListSerializer


class DoctorListCreateView(APIView):
    """
    GET  /api/doctors/ — Retrieve all doctors.
    POST /api/doctors/ — Add a new doctor (Authenticated users only).
    """

    permission_classes = [IsAuthenticated]

    def get(self, request):
        # Support filtering by specialization and availability
        queryset = Doctor.objects.select_related('created_by')
        specialization = request.query_params.get('specialization')
        is_available = request.query_params.get('is_available')

        if specialization:
            queryset = queryset.filter(specialization__iexact=specialization)
        if is_available is not None:
            queryset = queryset.filter(is_available=is_available.lower() == 'true')

        serializer = DoctorListSerializer(queryset, many=True)
        return Response(
            {
                "success": True,
                "count": queryset.count(),
                "data": serializer.data,
            },
            status=status.HTTP_200_OK,
        )

    def post(self, request):
        serializer = DoctorSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save(created_by=request.user)
            return Response(
                {
                    "success": True,
                    "message": "Doctor created successfully.",
                    "data": serializer.data,
                },
                status=status.HTTP_201_CREATED,
            )
        return Response(
            {"success": False, "errors": serializer.errors},
            status=status.HTTP_400_BAD_REQUEST,
        )


class DoctorDetailView(APIView):
    """
    GET    /api/doctors/<id>/ — Retrieve a specific doctor.
    PUT    /api/doctors/<id>/ — Update a specific doctor.
    DELETE /api/doctors/<id>/ — Delete a specific doctor.
    """

    permission_classes = [IsAuthenticated]

    def get_object(self, pk):
        try:
            return Doctor.objects.get(pk=pk)
        except Doctor.DoesNotExist:
            return None

    def get(self, request, pk):
        doctor = self.get_object(pk)
        if not doctor:
            return Response(
                {"success": False, "message": "Doctor not found."},
                status=status.HTTP_404_NOT_FOUND,
            )
        serializer = DoctorSerializer(doctor)
        return Response(
            {"success": True, "data": serializer.data},
            status=status.HTTP_200_OK,
        )

    def put(self, request, pk):
        doctor = self.get_object(pk)
        if not doctor:
            return Response(
                {"success": False, "message": "Doctor not found."},
                status=status.HTTP_404_NOT_FOUND,
            )
        # Only creator can update
        if doctor.created_by != request.user:
            return Response(
                {"success": False, "message": "You do not have permission to update this record."},
                status=status.HTTP_403_FORBIDDEN,
            )
        serializer = DoctorSerializer(doctor, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(
                {
                    "success": True,
                    "message": "Doctor updated successfully.",
                    "data": serializer.data,
                },
                status=status.HTTP_200_OK,
            )
        return Response(
            {"success": False, "errors": serializer.errors},
            status=status.HTTP_400_BAD_REQUEST,
        )

    def delete(self, request, pk):
        doctor = self.get_object(pk)
        if not doctor:
            return Response(
                {"success": False, "message": "Doctor not found."},
                status=status.HTTP_404_NOT_FOUND,
            )
        # Only creator can delete
        if doctor.created_by != request.user:
            return Response(
                {"success": False, "message": "You do not have permission to delete this record."},
                status=status.HTTP_403_FORBIDDEN,
            )
        doctor.delete()
        return Response(
            {"success": True, "message": "Doctor deleted successfully."},
            status=status.HTTP_200_OK,
        )
