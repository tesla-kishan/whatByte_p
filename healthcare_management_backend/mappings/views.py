from rest_framework import generics, status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from django.shortcuts import get_object_or_404
from django.db.models import Q
from .models import PatientDoctorMapping
from .serializers import PatientDoctorMappingSerializer, PatientDoctorMappingListSerializer
from patients.models import Patient
from doctors.models import Doctor


class PatientDoctorMappingListCreateView(generics.ListCreateAPIView):
    """View for listing and creating patient-doctor mappings"""
    permission_classes = [IsAuthenticated]
    
    def get_serializer_class(self):
        if self.request.method == 'GET':
            return PatientDoctorMappingListSerializer
        return PatientDoctorMappingSerializer
    
    def get_queryset(self):
        return PatientDoctorMapping.objects.all()


class PatientDoctorMappingDetailView(generics.RetrieveUpdateDestroyAPIView):
    """View for retrieving, updating, and deleting a specific patient-doctor mapping"""
    permission_classes = [IsAuthenticated]
    serializer_class = PatientDoctorMappingSerializer
    
    def get_queryset(self):
        return PatientDoctorMapping.objects.all()


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def get_patient_doctors(request, patient_id):
    """Get all doctors assigned to a specific patient"""
    try:
        patient = get_object_or_404(Patient, id=patient_id)
        mappings = PatientDoctorMapping.objects.filter(
            patient=patient, 
            is_active=True
        ).select_related('doctor')
        
        serializer = PatientDoctorMappingListSerializer(mappings, many=True)
        return Response({
            'patient': f"{patient.first_name} {patient.last_name}",
            'doctors': serializer.data
        }, status=status.HTTP_200_OK)
    except Exception as e:
        return Response(
            {'error': str(e)}, 
            status=status.HTTP_400_BAD_REQUEST
        )