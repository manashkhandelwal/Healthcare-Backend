# 🏥 Healthcare Backend API

A production-ready Django REST Framework backend for a healthcare management system with JWT authentication, patient & doctor management, and patient-doctor mapping.

---

## 📁 Project Structure

```
healthcare_backend/
│
├── manage.py
├── requirements.txt
├── .env.example                     # Copy to .env and configure
│
├── healthcare_backend/              # Core Django project config
│   ├── __init__.py
│   ├── settings.py                  # All settings, reads from .env
│   ├── urls.py                      # Root URL routing
│   └── wsgi.py
│
└── apps/                            # All Django applications
    ├── __init__.py
    │
    ├── authentication/              # Custom User model + JWT auth
    │   ├── __init__.py
    │   ├── apps.py
    │   ├── admin.py
    │   ├── models.py                # Custom User (email-based)
    │   ├── serializers.py           # Register / Login / Profile
    │   ├── views.py                 # RegisterView, LoginView, LogoutView
    │   └── urls.py
    │
    ├── patients/                    # Patient CRUD
    │   ├── __init__.py
    │   ├── apps.py
    │   ├── admin.py
    │   ├── models.py
    │   ├── serializers.py
    │   ├── views.py
    │   └── urls.py
    │
    ├── doctors/                     # Doctor CRUD
    │   ├── __init__.py
    │   ├── apps.py
    │   ├── admin.py
    │   ├── models.py
    │   ├── serializers.py
    │   ├── views.py
    │   └── urls.py
    │
    └── mappings/                    # Patient-Doctor Assignment
        ├── __init__.py
        ├── apps.py
        ├── admin.py
        ├── models.py
        ├── serializers.py
        ├── views.py
        └── urls.py
```

---

## ⚙️ Setup & Installation

### 1. Clone & Create Virtual Environment

```bash
git clone <your-repo-url>
cd healthcare_backend

python -m venv venv
source venv/bin/activate          # Linux/macOS
# venv\Scripts\activate           # Windows
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure Environment Variables

```bash
cp .env.example .env
```

Edit `.env` with your values:

```env
SECRET_KEY=your-very-secret-key-here
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1

DB_NAME=healthcare_db
DB_USER=postgres
DB_PASSWORD=your_postgres_password
DB_HOST=localhost
DB_PORT=5432

JWT_ACCESS_TOKEN_LIFETIME_MINUTES=60
JWT_REFRESH_TOKEN_LIFETIME_DAYS=7
```

### 4. Set Up PostgreSQL Database

```sql
-- Run in psql as superuser
CREATE DATABASE healthcare_db;
CREATE USER healthcare_user WITH PASSWORD 'your_password';
GRANT ALL PRIVILEGES ON DATABASE healthcare_db TO healthcare_user;
```

### 5. Run Migrations

```bash
python manage.py makemigrations authentication patients doctors mappings
python manage.py migrate
```

### 6. Create Superuser (Optional)

```bash
python manage.py createsuperuser
```

### 7. Start Development Server

```bash
python manage.py runserver
```

The API will be available at `http://127.0.0.1:8000/`

---

## 🔗 API Endpoints Reference

### Authentication

| Method | Endpoint | Auth Required | Description |
|--------|----------|:-------------:|-------------|
| POST | `/api/auth/register/` | ❌ | Register a new user |
| POST | `/api/auth/login/` | ❌ | Login and get JWT tokens |
| POST | `/api/auth/logout/` | ✅ | Blacklist refresh token |
| POST | `/api/auth/refresh/` | ❌ | Get new access token |
| GET | `/api/auth/profile/` | ✅ | Get current user's profile |

### Patients

| Method | Endpoint | Auth Required | Description |
|--------|----------|:-------------:|-------------|
| POST | `/api/patients/` | ✅ | Create a new patient |
| GET | `/api/patients/` | ✅ | List all patients (created by you) |
| GET | `/api/patients/<id>/` | ✅ | Get specific patient details |
| PUT | `/api/patients/<id>/` | ✅ | Update patient (partial update supported) |
| DELETE | `/api/patients/<id>/` | ✅ | Delete a patient |

### Doctors

| Method | Endpoint | Auth Required | Description |
|--------|----------|:-------------:|-------------|
| POST | `/api/doctors/` | ✅ | Add a new doctor |
| GET | `/api/doctors/` | ✅ | List all doctors |
| GET | `/api/doctors/<id>/` | ✅ | Get specific doctor details |
| PUT | `/api/doctors/<id>/` | ✅ | Update doctor (creator only) |
| DELETE | `/api/doctors/<id>/` | ✅ | Delete a doctor (creator only) |

**Doctor list supports query params:**
- `?specialization=CARDIOLOGY` — filter by specialization
- `?is_available=true` — filter by availability

### Patient-Doctor Mappings

| Method | Endpoint | Auth Required | Description |
|--------|----------|:-------------:|-------------|
| POST | `/api/mappings/` | ✅ | Assign a doctor to a patient |
| GET | `/api/mappings/` | ✅ | List all mappings |
| GET | `/api/mappings/<patient_id>/` | ✅ | Get all doctors for a patient |
| DELETE | `/api/mappings/remove/<id>/` | ✅ | Remove a doctor from a patient |

---

## 📬 Request & Response Examples

### Register
**POST** `/api/auth/register/`
```json
{
  "name": "John Doe",
  "email": "john@example.com",
  "password": "SecurePass123!",
  "password2": "SecurePass123!"
}
```
**Response 201:**
```json
{
  "success": true,
  "message": "User registered successfully.",
  "data": {
    "id": 1,
    "name": "John Doe",
    "email": "john@example.com",
    "tokens": {
      "refresh": "<refresh_token>",
      "access": "<access_token>"
    }
  }
}
```

### Login
**POST** `/api/auth/login/`
```json
{
  "email": "john@example.com",
  "password": "SecurePass123!"
}
```

### Create Patient
**POST** `/api/patients/`  
**Headers:** `Authorization: Bearer <access_token>`
```json
{
  "first_name": "Jane",
  "last_name": "Smith",
  "email": "jane@example.com",
  "phone": "9876543210",
  "date_of_birth": "1990-05-15",
  "gender": "F",
  "blood_group": "O+",
  "address": "123 Main Street",
  "city": "Mumbai",
  "state": "Maharashtra",
  "country": "India"
}
```

### Create Doctor
**POST** `/api/doctors/`  
**Headers:** `Authorization: Bearer <access_token>`
```json
{
  "first_name": "Rajiv",
  "last_name": "Sharma",
  "email": "dr.sharma@hospital.com",
  "phone": "9123456789",
  "specialization": "CARDIOLOGY",
  "license_number": "MCI-2024-00123",
  "years_of_experience": 15,
  "hospital_affiliation": "Apollo Hospital",
  "consultation_fee": "800.00",
  "is_available": true
}
```

### Assign Doctor to Patient
**POST** `/api/mappings/`  
**Headers:** `Authorization: Bearer <access_token>`
```json
{
  "patient": 1,
  "doctor": 1,
  "notes": "Patient referred for cardiac consultation."
}
```

---

## 🔐 Authentication Notes

- All protected endpoints require: `Authorization: Bearer <access_token>` header.
- Access tokens expire after 60 minutes (configurable).
- Use `POST /api/auth/refresh/` with your refresh token to get a new access token.
- Use `POST /api/auth/logout/` to blacklist refresh tokens on logout.

---

## 🛡️ Security Features

- **JWT Authentication** via `djangorestframework-simplejwt`
- **Token Blacklisting** on logout (refresh tokens are invalidated)
- **Password Validation** using Django's built-in validators
- **Ownership Enforcement**: patients can only be viewed/edited by the user who created them; doctor edits/deletes restricted to creator
- **Environment Variables** for all sensitive configuration
- **CORS Headers** configured via `django-cors-headers`
- **Unique Constraints** on doctor email and license number

---

## 🗃️ Database Models

### User
`email` (unique), `name`, `is_active`, `is_staff`, `created_at`, `updated_at`

### Patient
`created_by` (FK→User), `first_name`, `last_name`, `email`, `phone`, `date_of_birth`, `gender`, `blood_group`, `address`, `city`, `state`, `country`, `medical_history`, `allergies`, `emergency_contact_name`, `emergency_contact_phone`

### Doctor
`created_by` (FK→User), `first_name`, `last_name`, `email` (unique), `phone`, `specialization`, `license_number` (unique), `years_of_experience`, `hospital_affiliation`, `consultation_fee`, `bio`, `is_available`

### PatientDoctorMapping
`patient` (FK→Patient), `doctor` (FK→Doctor), `assigned_by` (FK→User), `notes`  
*Unique together: (patient, doctor)*

---

## 🧪 Testing with Postman

1. Import all endpoints using the table above.
2. Register a user → copy the `access` token.
3. In Postman: set `Authorization` → `Bearer Token` → paste token.
4. Create patients, doctors, then map them.
5. Test error cases (duplicate email, wrong password, unauthorized access).

---

## 📝 Admin Panel

Access the Django admin at `http://127.0.0.1:8000/admin/` using your superuser credentials to view and manage all records.
