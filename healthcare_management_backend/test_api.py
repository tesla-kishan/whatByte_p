#!/usr/bin/env python
"""
Quick API test script for Healthcare Management Backend
Run this script to test the API endpoints
"""

import requests
import json
import sys

BASE_URL = "http://localhost:8000/api"

def test_api():
    """Test the healthcare API endpoints"""
    print("🏥 Testing Healthcare Management API")
    print("=" * 50)
    
    # Test 1: Register a new user
    print("1. Testing user registration...")
    register_data = {
        "username": "testuser",
        "email": "test@example.com",
        "first_name": "Test",
        "last_name": "User",
        "password": "testpassword123",
        "password_confirm": "testpassword123"
    }
    
    try:
        response = requests.post(f"{BASE_URL}/auth/register/", json=register_data)
        if response.status_code == 201:
            print("✅ User registration successful")
            user_data = response.json()
            access_token = user_data['tokens']['access']
            print(f"   User ID: {user_data['user']['id']}")
        else:
            print(f"❌ Registration failed: {response.status_code}")
            print(f"   Response: {response.text}")
            return False
    except requests.exceptions.ConnectionError:
        print("❌ Cannot connect to server. Make sure the server is running.")
        print("   Run: ./start_dev.sh")
        return False
    except Exception as e:
        print(f"❌ Registration error: {e}")
        return False
    
    # Test 2: Create a patient
    print("\n2. Testing patient creation...")
    patient_data = {
        "first_name": "Jane",
        "last_name": "Smith",
        "date_of_birth": "1990-05-15",
        "gender": "F",
        "phone_number": "+1234567890",
        "email": "jane@example.com",
        "address": "123 Main St, City, State",
        "emergency_contact_name": "John Smith",
        "emergency_contact_phone": "+1234567891",
        "medical_history": "No significant medical history",
        "allergies": "None known"
    }
    
    headers = {"Authorization": f"Bearer {access_token}"}
    
    try:
        response = requests.post(f"{BASE_URL}/patients/", json=patient_data, headers=headers)
        if response.status_code == 201:
            print("✅ Patient creation successful")
            patient_id = response.json()['id']
            print(f"   Patient ID: {patient_id}")
        else:
            print(f"❌ Patient creation failed: {response.status_code}")
            print(f"   Response: {response.text}")
            return False
    except Exception as e:
        print(f"❌ Patient creation error: {e}")
        return False
    
    # Test 3: Create a doctor
    print("\n3. Testing doctor creation...")
    doctor_data = {
        "first_name": "Dr. Michael",
        "last_name": "Johnson",
        "specialization": "Cardiology",
        "license_number": "MD123456",
        "phone_number": "+1234567892",
        "email": "dr.johnson@example.com",
        "address": "456 Medical Center, City, State",
        "years_of_experience": 10,
        "education": "MD from Harvard Medical School",
        "bio": "Experienced cardiologist",
        "consultation_fee": 150.00,
        "is_available": True
    }
    
    try:
        response = requests.post(f"{BASE_URL}/doctors/", json=doctor_data, headers=headers)
        if response.status_code == 201:
            print("✅ Doctor creation successful")
            doctor_id = response.json()['id']
            print(f"   Doctor ID: {doctor_id}")
        else:
            print(f"❌ Doctor creation failed: {response.status_code}")
            print(f"   Response: {response.text}")
            return False
    except Exception as e:
        print(f"❌ Doctor creation error: {e}")
        return False
    
    # Test 4: Create patient-doctor mapping
    print("\n4. Testing patient-doctor mapping...")
    mapping_data = {
        "patient": patient_id,
        "doctor": doctor_id,
        "notes": "Regular checkup appointment"
    }
    
    try:
        response = requests.post(f"{BASE_URL}/mappings/", json=mapping_data, headers=headers)
        if response.status_code == 201:
            print("✅ Patient-doctor mapping successful")
            mapping_id = response.json()['id']
            print(f"   Mapping ID: {mapping_id}")
        else:
            print(f"❌ Mapping creation failed: {response.status_code}")
            print(f"   Response: {response.text}")
            return False
    except Exception as e:
        print(f"❌ Mapping creation error: {e}")
        return False
    
    # Test 5: List patients
    print("\n5. Testing patient list...")
    try:
        response = requests.get(f"{BASE_URL}/patients/", headers=headers)
        if response.status_code == 200:
            patients = response.json()
            print(f"✅ Patient list retrieved: {len(patients['results'])} patients")
        else:
            print(f"❌ Patient list failed: {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ Patient list error: {e}")
        return False
    
    # Test 6: List doctors
    print("\n6. Testing doctor list...")
    try:
        response = requests.get(f"{BASE_URL}/doctors/", headers=headers)
        if response.status_code == 200:
            doctors = response.json()
            print(f"✅ Doctor list retrieved: {len(doctors['results'])} doctors")
        else:
            print(f"❌ Doctor list failed: {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ Doctor list error: {e}")
        return False
    
    print("\n" + "=" * 50)
    print("🎉 All API tests passed! Healthcare backend is working correctly.")
    print("\nYou can now:")
    print("- Access the API at: http://localhost:8000/api/")
    print("- Access admin panel at: http://localhost:8000/admin/")
    print("- Use the API endpoints with the JWT token for authentication")
    
    return True

if __name__ == "__main__":
    success = test_api()
    sys.exit(0 if success else 1)
