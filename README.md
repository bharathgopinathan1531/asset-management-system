# Asset Management System

A production-ready backend application built with **FastAPI** for managing company assets, employee asset allocation, authentication, authorization, and role-based access control.

---

# Features

## Authentication & Authorization
- User Registration
- User Login
- JWT Authentication
- Role-Based Authorization (Admin & Employee)

## Asset Management
- Create Asset
- View All Assets
- View Asset by ID
- Update Asset
- Delete Asset (Soft Delete)
- Unique Asset Tag Validation

## Asset Allocation
- Allocate Assets to Employees
- Prevent Duplicate Allocation
- Return Assets
- Update Allocation Status
- View Allocation Details

## Reports & Search
- View Assets Assigned to Employees
- Search Assets by Name
- Search Assets by Asset Tag
- Filter Assets by Status
- Pagination Support

## Security
- JWT Token Authentication
- Protected APIs
- Admin-only Asset Management
- Employees Can View Only Their Assigned Assets

## Logging
- Application logging using Python's built-in logging module
- Logs important events such as:
  - User Login
  - User Registration
  - Asset Creation
  - Asset Update
  - Asset Deletion
  - Asset Allocation
  - Allocation Updates
- Helps with debugging and application monitoring

---

# Tech Stack

- Python 3.9+
- FastAPI
- SQLAlchemy
- SQLite
- Pydantic
- JWT Authentication
- Passlib (bcrypt)
- Uvicorn
- Pytest
- Docker

---

# Project Structure

```text
asset_management_system/
│
├── app/
│   ├── auth/
│   │   ├── hashing.py
│   │   ├── jwt_handler.py
│   │   ├── oauth2.py
│   │   └── role_checker.py
│   │
│   ├── routes/
│   │   ├── auth.py
│   │   ├── assets.py
│   │   └── allocations.py
│   │
│   ├── services/
│   │   ├── asset_service.py
│   │   └── allocation_service.py
│   │
│   ├── database.py
│   ├── dependencies.py
│   ├── logger.py
│   ├── models.py
│   ├── schemas.py
│   └── main.py
│
├── tests/
│   ├── test_auth.py
│   ├── test_assets.py
│   └── test_allocations.py
│
├── screenshots/
│
├── asset_management.db
├── schema.sql
├── requirements.txt
├── Dockerfile
├── .gitignore
├── README.md
└── pytest.ini (optional)
```

---

# Installation

## Clone Repository

```bash
git clone <repository_url>
```

## Navigate to Project

```bash
cd asset_management_system
```

## Create Virtual Environment

```bash
python -m venv venv
```

## Activate Virtual Environment

### Windows

```bash
venv\Scripts\activate
```

### Linux / Mac

```bash
source venv/bin/activate
```

## Install Dependencies

```bash
pip install -r requirements.txt
```

## Run the Application

```bash
uvicorn app.main:app --reload
```

Application

```
http://127.0.0.1:8000
```

Swagger

```
http://127.0.0.1:8000/docs
```

ReDoc

```
http://127.0.0.1:8000/redoc
```

---

# API Usage

## Authentication APIs

### Register

```
POST /auth/register
```

### Login

```
POST /auth/login
```

Returns JWT Access Token.

---

## Asset APIs

### Create Asset

```
POST /assets/
```

### Get All Assets

```
GET /assets/
```

### Get Asset By ID

```
GET /assets/{asset_id}
```

### Update Asset

```
PUT /assets/{asset_id}
```

### Delete Asset

```
DELETE /assets/{asset_id}
```

---

## Allocation APIs

### Allocate Asset

```
POST /allocations/
```

### Get All Allocations

```
GET /allocations/
```

### Get Allocation By ID

```
GET /allocations/{allocation_id}
```

### Update Allocation

```
PUT /allocations/{allocation_id}
```

---

# Reports APIs

### Employee Assigned Assets

```
GET /assets/employee/{employee_id}
```

### Search Assets by Name

```
GET /assets/search/?asset_name=HP
```

### Search Assets by Tag

```
GET /assets/search/?asset_tag=LAP001
```

### Filter Assets

```
GET /assets/status/?status=Available
```

### Pagination

```
GET /assets/pagination/?page=1&limit=5
```

---

# Authentication

1. Register User
2. Login
3. Copy JWT Token
4. Click **Authorize** in Swagger
5. Enter Username & Password
6. Access Protected APIs

---

# Testing

Run Unit Tests

```bash
pytest
```

Expected Output

```
==================== test session starts ====================

test_auth.py ........
test_assets.py ......
test_allocations.py ..

===================== 9 passed =====================
```

---

# Logging

Application logging is implemented using Python's **logging** module.

Logged Events

- User Registration
- User Login
- Asset Creation
- Asset Update
- Asset Deletion
- Asset Allocation
- Allocation Status Updates

Benefits

- Easier Debugging
- Error Tracking
- Application Monitoring
- Better Maintainability

---

# Docker

Build Docker Image

```bash
docker build -t asset-management-system .
```

Run Docker Container

```bash
docker run -d -p 8000:8000 asset-management-system
```

---

# Screenshots

Store the following screenshots inside the **screenshots/** folder.

- swagger_APIs.png
- register_api.png
- login_api.png
- create_asset.png
- get_assets.png
- get_asset_by_id.png
- update_asset.png
- delete_asset.png
- create_allocation.png
- get_allocation.png
- update_allocation.png
- employee_assets.png
- search_assets_by_name.png
- search_assets_by_tag.png
- pagination_assets.png
- pytest_passed.png

---

# Future Enhancements

- Email Notifications
- Asset Maintenance Tracking
- Audit Logs
- Dashboard Analytics
- Excel/PDF Report Export
- File Upload Support
- API Versioning

---

# Author

**Bharath G**

Backend Developer

---

# License

This project is developed for educational and assessment purposes.