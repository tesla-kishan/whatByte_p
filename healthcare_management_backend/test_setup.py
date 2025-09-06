#!/usr/bin/env python
"""
Simple test script to verify the healthcare backend setup
Run this script to test if everything is configured correctly
"""

import os
import sys
import django
from django.conf import settings
from django.test.utils import get_runner

def test_setup():
    """Test if the Django setup is working correctly"""
    print("Testing Healthcare Backend Setup...")
    print("=" * 50)
    
    # Test 1: Check if Django can start
    try:
        os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'healthcare_backend.settings')
        django.setup()
        print("✓ Django setup successful")
    except Exception as e:
        print(f"✗ Django setup failed: {e}")
        return False
    
    # Test 2: Check if models can be imported
    try:
        from accounts.models import User
        from patients.models import Patient
        from doctors.models import Doctor
        from mappings.models import PatientDoctorMapping
        print("✓ All models imported successfully")
    except Exception as e:
        print(f"✗ Model import failed: {e}")
        return False
    
    # Test 3: Check if serializers can be imported
    try:
        from accounts.serializers import UserRegistrationSerializer, UserLoginSerializer
        from patients.serializers import PatientSerializer
        from doctors.serializers import DoctorSerializer
        from mappings.serializers import PatientDoctorMappingSerializer
        print("✓ All serializers imported successfully")
    except Exception as e:
        print(f"✗ Serializer import failed: {e}")
        return False
    
    # Test 4: Check if views can be imported
    try:
        from accounts.views import register, login, profile
        from patients.views import PatientListCreateView, PatientDetailView
        from doctors.views import DoctorListCreateView, DoctorDetailView
        from mappings.views import PatientDoctorMappingListCreateView
        print("✓ All views imported successfully")
    except Exception as e:
        print(f"✗ View import failed: {e}")
        return False
    
    # Test 5: Check database configuration
    try:
        db_config = settings.DATABASES['default']
        print(f"✓ Database configured: {db_config['ENGINE']}")
    except Exception as e:
        print(f"✗ Database configuration failed: {e}")
        return False
    
    # Test 6: Check JWT configuration
    try:
        jwt_config = settings.SIMPLE_JWT
        print("✓ JWT configuration loaded")
    except Exception as e:
        print(f"✗ JWT configuration failed: {e}")
        return False
    
    print("=" * 50)
    print("✓ All tests passed! Healthcare backend is ready to use.")
    print("\nNext steps:")
    print("1. Run: python manage.py setup_database")
    print("2. Run: python manage.py runserver")
    print("3. Access API at: http://localhost:8000/")
    print("4. Access admin at: http://localhost:8000/admin/")
    
    return True

if __name__ == '__main__':
    success = test_setup()
    sys.exit(0 if success else 1)
