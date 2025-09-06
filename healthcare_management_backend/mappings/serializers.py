from rest_framework import serializers
from .models import PatientDoctorMapping
from patients.serializers import PatientListSerializer
from doctors.serializers import DoctorListSerializer


class PatientDoctorMappingSerializer(serializers.ModelSerializer):
    """Serializer for PatientDoctorMapping model"""
    patient_details = PatientListSerializer(source='patient', read_only=True)
    doctor_details = DoctorListSerializer(source='doctor', read_only=True)
    
    class Meta:
        model = PatientDoctorMapping
        fields = '__all__'
        read_only_fields = ('assigned_by', 'assigned_date', 'created_at', 'updated_at')

    def create(self, validated_data):
        validated_data['assigned_by'] = self.context['request'].user
        return super().create(validated_data)


class PatientDoctorMappingListSerializer(serializers.ModelSerializer):
    """Serializer for PatientDoctorMapping list view"""
    patient_name = serializers.CharField(source='patient.__str__', read_only=True)
    doctor_name = serializers.CharField(source='doctor.__str__', read_only=True)
    assigned_by_name = serializers.CharField(source='assigned_by.get_full_name', read_only=True)
    
    class Meta:
        model = PatientDoctorMapping
        fields = ('id', 'patient_name', 'doctor_name', 'assigned_by_name', 
                 'assigned_date', 'is_active', 'notes')
