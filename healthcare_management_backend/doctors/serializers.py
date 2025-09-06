from rest_framework import serializers
from .models import Doctor


class DoctorSerializer(serializers.ModelSerializer):
    """Serializer for Doctor model"""
    class Meta:
        model = Doctor
        fields = '__all__'
        read_only_fields = ('user', 'created_at', 'updated_at')

    def create(self, validated_data):
        validated_data['user'] = self.context['request'].user
        return super().create(validated_data)


class DoctorListSerializer(serializers.ModelSerializer):
    """Serializer for Doctor list view"""
    class Meta:
        model = Doctor
        fields = ('id', 'first_name', 'last_name', 'specialization', 'license_number', 
                 'phone_number', 'email', 'years_of_experience', 'consultation_fee', 
                 'is_available', 'created_at')
