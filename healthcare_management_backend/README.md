# Healthcare Management Backend

A comprehensive Django REST Framework backend system for healthcare management with JWT authentication, patient and doctor management, and patient-doctor mapping functionality.

## Features

- **User Authentication**: JWT-based authentication with registration and login
- **Patient Management**: CRUD operations for patient records
- **Doctor Management**: CRUD operations for doctor profiles
- **Patient-Doctor Mapping**: Assign doctors to patients
- **Secure API**: All endpoints protected with JWT authentication
- **PostgreSQL Database**: Robust database support
- **RESTful API**: Clean and consistent API design

## Technology Stack

- **Backend**: Django 4.2.7
- **API Framework**: Django REST Framework 3.14.0
- **Authentication**: JWT with djangorestframework-simplejwt
- **Database**: PostgreSQL
- **Environment Management**: python-decouple
- **CORS**: django-cors-headers

## Project Structure

```
healthcare-management/
├── healthcare_backend/          # Main Django project
│   ├── settings.py             # Project settings
│   ├── urls.py                 # Main URL configuration
│   └── wsgi.py                 # WSGI configuration
├── accounts/                   # User authentication app
│   ├── models.py              # Custom User model
│   ├── serializers.py         # User serializers
│   ├── views.py               # Authentication views
│   └── urls.py                # Auth URL patterns
├── patients/                   # Patient management app
│   ├── models.py              # Patient model
│   ├── serializers.py         # Patient serializers
│   ├── views.py               # Patient views
│   └── urls.py                # Patient URL patterns
├── doctors/                    # Doctor management app
│   ├── models.py              # Doctor model
│   ├── serializers.py         # Doctor serializers
│   ├── views.py               # Doctor views
│   └── urls.py                # Doctor URL patterns
├── mappings/                   # Patient-Doctor mapping app
│   ├── models.py              # Mapping model
│   ├── serializers.py         # Mapping serializers
│   ├── views.py               # Mapping views
│   └── urls.py                # Mapping URL patterns
├── requirements.txt            # Python dependencies
├── env.example                 # Environment variables template
└── README.md                   # This file
```

## Installation and Setup

### Prerequisites

- Python 3.8+
- PostgreSQL 12+
- pip (Python package installer)

### 1. Clone the Repository

```bash
git clone <repository-url>
cd healthcare-management
```

### 2. Create Virtual Environment

```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Environment Configuration

Copy the environment template and configure your settings:

```bash
cp env.example .env
```

Edit `.env` file with your configuration:

```env
SECRET_KEY=your-secret-key-here
DEBUG=True
DATABASE_NAME=healthcare_db
DATABASE_USER=your-db-user
DATABASE_PASSWORD=your-db-password
DATABASE_HOST=localhost
DATABASE_PORT=5432
```

### 5. Database Setup

#### Option 1: Development Setup (SQLite - Recommended for testing)

```bash
# Use development settings with SQLite
export DJANGO_SETTINGS_MODULE=healthcare_backend.settings_dev
python manage.py setup_database
```

#### Option 2: Production Setup (PostgreSQL)

1. Install PostgreSQL dependencies:
```bash
pip install -r requirements.txt
```

2. Create PostgreSQL database:
```sql
CREATE DATABASE healthcare_db;
```

3. Configure environment variables in `.env` file

4. Run setup:
```bash
python manage.py setup_database
```

#### Option 3: Manual Setup

1. Run migrations:
```bash
python manage.py makemigrations
python manage.py migrate
```

2. Create superuser:
```bash
python manage.py createsuperuser
```

### 6. Run the Server

#### Development Mode (SQLite)
```bash
export DJANGO_SETTINGS_MODULE=healthcare_backend.settings_dev
python manage.py runserver
```

#### Production Mode (PostgreSQL)
```bash
python manage.py runserver
```

The API will be available at `http://localhost:8000/`

## API Endpoints

### Authentication Endpoints

| Method | Endpoint | Description | Authentication |
|--------|----------|-------------|----------------|
| POST | `/api/auth/register/` | Register a new user | None |
| POST | `/api/auth/login/` | Login user | None |
| GET | `/api/auth/profile/` | Get user profile | Required |
| POST | `/api/auth/refresh/` | Refresh JWT token | None |

### Patient Management Endpoints

| Method | Endpoint | Description | Authentication |
|--------|----------|-------------|----------------|
| GET | `/api/patients/` | List all patients | Required |
| POST | `/api/patients/` | Create new patient | Required |
| GET | `/api/patients/{id}/` | Get patient details | Required |
| PUT | `/api/patients/{id}/` | Update patient | Required |
| DELETE | `/api/patients/{id}/` | Delete patient | Required |

### Doctor Management Endpoints

| Method | Endpoint | Description | Authentication |
|--------|----------|-------------|----------------|
| GET | `/api/doctors/` | List all doctors | Required |
| POST | `/api/doctors/` | Create new doctor | Required |
| GET | `/api/doctors/{id}/` | Get doctor details | Required |
| PUT | `/api/doctors/{id}/` | Update doctor | Required |
| DELETE | `/api/doctors/{id}/` | Delete doctor | Required |

### Patient-Doctor Mapping Endpoints

| Method | Endpoint | Description | Authentication |
|--------|----------|-------------|----------------|
| GET | `/api/mappings/` | List all mappings | Required |
| POST | `/api/mappings/` | Create new mapping | Required |
| GET | `/api/mappings/{id}/` | Get mapping details | Required |
| PUT | `/api/mappings/{id}/` | Update mapping | Required |
| DELETE | `/api/mappings/{id}/` | Delete mapping | Required |
| GET | `/api/mappings/patient/{patient_id}/` | Get doctors for patient | Required |

## API Usage Examples

### 1. User Registration

```bash
curl -X POST http://localhost:8000/api/auth/register/ \
  -H "Content-Type: application/json" \
  -d '{
    "username": "john_doe",
    "email": "john@example.com",
    "first_name": "John",
    "last_name": "Doe",
    "password": "securepassword123",
    "password_confirm": "securepassword123"
  }'
```

### 2. User Login

```bash
curl -X POST http://localhost:8000/api/auth/login/ \
  -H "Content-Type: application/json" \
  -d '{
    "email": "john@example.com",
    "password": "securepassword123"
  }'
```

### 3. Create Patient (with JWT token)

```bash
curl -X POST http://localhost:8000/api/patients/ \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer YOUR_JWT_TOKEN" \
  -d '{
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
  }'
```

### 4. Create Doctor (with JWT token)

```bash
curl -X POST http://localhost:8000/api/doctors/ \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer YOUR_JWT_TOKEN" \
  -d '{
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
  }'
```

### 5. Assign Doctor to Patient

```bash
curl -X POST http://localhost:8000/api/mappings/ \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer YOUR_JWT_TOKEN" \
  -d '{
    "patient": 1,
    "doctor": 1,
    "notes": "Regular checkup appointment"
  }'
```

## Data Models

### User Model
- Custom user model extending Django's AbstractUser
- Fields: username, email, first_name, last_name, created_at, updated_at

### Patient Model
- Fields: user (FK), first_name, last_name, date_of_birth, gender, phone_number, email, address, emergency_contact_name, emergency_contact_phone, medical_history, allergies, created_at, updated_at

### Doctor Model
- Fields: user (FK), first_name, last_name, specialization, license_number, phone_number, email, address, years_of_experience, education, bio, consultation_fee, is_available, created_at, updated_at

### PatientDoctorMapping Model
- Fields: patient (FK), doctor (FK), assigned_by (FK), assigned_date, notes, is_active, created_at, updated_at

## Security Features

- JWT-based authentication
- Password validation
- CORS configuration
- Environment variable management
- User-specific data access (patients are filtered by user)

## Testing

You can test the API using:

1. **Postman**: Import the API endpoints and test with JWT tokens
2. **curl**: Use the examples provided above
3. **Django Admin**: Access at `http://localhost:8000/admin/` with superuser credentials

## Development

### Running Tests

```bash
python manage.py test
```

### Creating Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### Django Admin

Access the admin interface at `http://localhost:8000/admin/` to manage data through the web interface.

## Production Deployment

For production deployment:

1. Set `DEBUG=False` in your environment variables
2. Use a production-ready database
3. Configure proper CORS settings
4. Use environment variables for all sensitive data
5. Set up proper logging
6. Use a production WSGI server like Gunicorn

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests for new functionality
5. Submit a pull request

## License

This project is licensed under the MIT License.

## Support

For support and questions, please create an issue in the repository.
