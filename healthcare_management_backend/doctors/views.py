from rest_framework import generics, status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from django.shortcuts import get_object_or_404
from .models import Doctor
from .serializers import DoctorSerializer, DoctorListSerializer


class DoctorListCreateView(generics.ListCreateAPIView):
    """View for listing and creating doctors"""
    permission_classes = [IsAuthenticated]
    
    def get_serializer_class(self):
        if self.request.method == 'GET':
            return DoctorListSerializer
        return DoctorSerializer
    
    def get_queryset(self):
        return Doctor.objects.all()


class DoctorDetailView(generics.RetrieveUpdateDestroyAPIView):
    """View for retrieving, updating, and deleting a specific doctor"""
    permission_classes = [IsAuthenticated]
    serializer_class = DoctorSerializer
    
    def get_queryset(self):
        return Doctor.objects.all()