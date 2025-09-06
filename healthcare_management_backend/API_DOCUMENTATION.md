# Healthcare Management API Documentation

## Base URL
```
http://localhost:8000/api/
```

## Authentication
All endpoints (except registration and login) require JWT authentication. Include the JWT token in the Authorization header:
```
Authorization: Bearer <your_jwt_token>
```

## Response Format
All API responses are in JSON format.

### Success Response
```json
{
  "data": {...},
  "message": "Success message"
}
```

### Error Response
```json
{
  "error": "Error message",
  "details": {...}
}
```

## Endpoints

### Authentication

#### Register User
- **POST** `/auth/register/`
- **Description**: Register a new user
- **Authentication**: None required
- **Request Body**:
```json
{
  "username": "john_doe",
  "email": "john@example.com",
  "first_name": "John",
  "last_name": "Doe",
  "password": "securepassword123",
  "password_confirm": "securepassword123"
}
```
- **Response**:
```json
{
  "user": {
    "id": 1,
    "username": "john_doe",
    "email": "john@example.com",
    "first_name": "John",
    "last_name": "Doe",
    "date_joined": "2024-01-01T00:00:00Z"
  },
  "tokens": {
    "refresh": "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9...",
    "access": "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9..."
  }
}
```

#### Login User
- **POST** `/auth/login/`
- **Description**: Login user and get JWT tokens
- **Authentication**: None required
- **Request Body**:
```json
{
  "email": "john@example.com",
  "password": "securepassword123"
}
```
- **Response**: Same as registration response

#### Get User Profile
- **GET** `/auth/profile/`
- **Description**: Get current user profile
- **Authentication**: Required
- **Response**:
```json
{
  "id": 1,
  "username": "john_doe",
  "email": "john@example.com",
  "first_name": "John",
  "last_name": "Doe",
  "date_joined": "2024-01-01T00:00:00Z"
}
```

#### Refresh Token
- **POST** `/auth/refresh/`
- **Description**: Refresh JWT access token
- **Authentication**: None required
- **Request Body**:
```json
{
  "refresh": "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9..."
}
```

### Patient Management

#### List Patients
- **GET** `/patients/`
- **Description**: Get all patients created by authenticated user
- **Authentication**: Required
- **Response**:
```json
{
  "count": 1,
  "next": null,
  "previous": null,
  "results": [
    {
      "id": 1,
      "first_name": "Jane",
      "last_name": "Smith",
      "date_of_birth": "1990-05-15",
      "gender": "F",
      "phone_number": "+1234567890",
      "email": "jane@example.com",
      "created_at": "2024-01-01T00:00:00Z"
    }
  ]
}
```

#### Create Patient
- **POST** `/patients/`
- **Description**: Create a new patient
- **Authentication**: Required
- **Request Body**:
```json
{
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
```

#### Get Patient Details
- **GET** `/patients/{id}/`
- **Description**: Get detailed information about a specific patient
- **Authentication**: Required

#### Update Patient
- **PUT** `/patients/{id}/`
- **Description**: Update patient information
- **Authentication**: Required

#### Delete Patient
- **DELETE** `/patients/{id}/`
- **Description**: Delete a patient record
- **Authentication**: Required

### Doctor Management

#### List Doctors
- **GET** `/doctors/`
- **Description**: Get all doctors
- **Authentication**: Required
- **Response**:
```json
{
  "count": 1,
  "next": null,
  "previous": null,
  "results": [
    {
      "id": 1,
      "first_name": "Dr. Michael",
      "last_name": "Johnson",
      "specialization": "Cardiology",
      "license_number": "MD123456",
      "phone_number": "+1234567892",
      "email": "dr.johnson@example.com",
      "years_of_experience": 10,
      "consultation_fee": "150.00",
      "is_available": true,
      "created_at": "2024-01-01T00:00:00Z"
    }
  ]
}
```

#### Create Doctor
- **POST** `/doctors/`
- **Description**: Create a new doctor
- **Authentication**: Required
- **Request Body**:
```json
{
  "first_name": "Dr. Michael",
  "last_name": "Johnson",
  "specialization": "Cardiology",
  "license_number": "MD123456",
  "phone_number": "+1234567892",
  "email": "dr.johnson@example.com",
  "address": "456 Medical Center, City, State",
  "years_of_experience": 10,
  "education": "MD from Harvard Medical School",
  "bio": "Experienced cardiologist with expertise in heart diseases",
  "consultation_fee": 150.00,
  "is_available": true
}
```

#### Get Doctor Details
- **GET** `/doctors/{id}/`
- **Description**: Get detailed information about a specific doctor
- **Authentication**: Required

#### Update Doctor
- **PUT** `/doctors/{id}/`
- **Description**: Update doctor information
- **Authentication**: Required

#### Delete Doctor
- **DELETE** `/doctors/{id}/`
- **Description**: Delete a doctor record
- **Authentication**: Required

### Patient-Doctor Mapping

#### List Mappings
- **GET** `/mappings/`
- **Description**: Get all patient-doctor mappings
- **Authentication**: Required
- **Response**:
```json
{
  "count": 1,
  "next": null,
  "previous": null,
  "results": [
    {
      "id": 1,
      "patient_name": "Jane Smith",
      "doctor_name": "Dr. Michael Johnson (Cardiology)",
      "assigned_by_name": "John Doe",
      "assigned_date": "2024-01-01T00:00:00Z",
      "is_active": true,
      "notes": "Regular checkup appointment"
    }
  ]
}
```

#### Create Mapping
- **POST** `/mappings/`
- **Description**: Assign a doctor to a patient
- **Authentication**: Required
- **Request Body**:
```json
{
  "patient": 1,
  "doctor": 1,
  "notes": "Regular checkup appointment"
}
```

#### Get Mapping Details
- **GET** `/mappings/{id}/`
- **Description**: Get detailed information about a specific mapping
- **Authentication**: Required

#### Update Mapping
- **PUT** `/mappings/{id}/`
- **Description**: Update mapping information
- **Authentication**: Required

#### Delete Mapping
- **DELETE** `/mappings/{id}/`
- **Description**: Remove a doctor from a patient
- **Authentication**: Required

#### Get Patient's Doctors
- **GET** `/mappings/patient/{patient_id}/`
- **Description**: Get all doctors assigned to a specific patient
- **Authentication**: Required
- **Response**:
```json
{
  "patient": "Jane Smith",
  "doctors": [
    {
      "id": 1,
      "patient_name": "Jane Smith",
      "doctor_name": "Dr. Michael Johnson (Cardiology)",
      "assigned_by_name": "John Doe",
      "assigned_date": "2024-01-01T00:00:00Z",
      "is_active": true,
      "notes": "Regular checkup appointment"
    }
  ]
}
```

## Error Codes

| Status Code | Description |
|-------------|-------------|
| 200 | OK - Request successful |
| 201 | Created - Resource created successfully |
| 400 | Bad Request - Invalid request data |
| 401 | Unauthorized - Authentication required |
| 403 | Forbidden - Access denied |
| 404 | Not Found - Resource not found |
| 500 | Internal Server Error - Server error |

## Field Validations

### Patient Fields
- `first_name`, `last_name`: Required, max 50 characters
- `date_of_birth`: Required, valid date
- `gender`: Required, choices: 'M', 'F', 'O'
- `phone_number`: Required, max 15 characters
- `email`: Optional, valid email format
- `address`: Required
- `emergency_contact_name`: Required, max 100 characters
- `emergency_contact_phone`: Required, max 15 characters

### Doctor Fields
- `first_name`, `last_name`: Required, max 50 characters
- `specialization`: Required, choices from predefined list
- `license_number`: Required, max 50 characters, unique
- `phone_number`: Required, max 15 characters
- `email`: Required, valid email format
- `address`: Required
- `years_of_experience`: Required, positive integer
- `education`: Required
- `consultation_fee`: Required, decimal with 2 decimal places
- `is_available`: Boolean, defaults to true

### Mapping Fields
- `patient`: Required, valid patient ID
- `doctor`: Required, valid doctor ID
- `notes`: Optional
- `is_active`: Boolean, defaults to true

## Pagination
List endpoints support pagination with the following parameters:
- `page`: Page number (default: 1)
- `page_size`: Number of items per page (default: 20, max: 100)

## Filtering and Searching
- Patient list: Filtered by authenticated user
- Doctor list: No filtering (all doctors visible)
- Mapping list: No filtering (all mappings visible)

## Rate Limiting
Currently no rate limiting is implemented. Consider implementing rate limiting for production use.
