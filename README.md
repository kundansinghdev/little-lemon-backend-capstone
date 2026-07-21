# Little Lemon Web Application - Meta Back-End Developer Capstone Project

Welcome to the **Little Lemon Web Application**, built as the Capstone Project for the **Meta Back-End Developer Professional Certificate** on Coursera.

This production-grade backend application is built using **Django** and **Django REST Framework (DRF)**. It features a complete REST API system for managing restaurant menu items, customer table bookings, user registration, token authentication, custom permissions, static HTML landing pages, and a comprehensive unit testing suite.

---

## 📋 Table of Contents

- [Project Overview](#-project-overview)
- [Features](#-features)
- [Technology Stack](#-technology-stack)
- [Project Structure](#-project-structure)
- [Installation Steps](#-installation-steps)
- [Environment Variables](#-environment-variables)
- [Database Configuration](#-database-configuration)
- [Migration Commands](#-migration-commands)
- [Run Commands](#-run-commands)
- [API Documentation](#-api-documentation)
- [Authentication](#-authentication)
- [Unit Testing](#-unit-testing)
- [Insomnia Testing Guide](#-insomnia-testing-guide)
- [Screenshots](#-screenshots)
- [Author](#-author)

---

## ℹ️ Project Overview

Little Lemon is a family-owned Mediterranean restaurant located in Chicago. This web application provides a full-featured backend API and web interface supporting:
- Serving dynamic/static web assets and templates using Django.
- Restaurant menu catalog management (CRUD operations via REST APIs).
- Online table reservation booking engine.
- User account registration and Secure Token Authentication using Djoser and DRF.
- Role-based permissions allowing public menu browsing while securing administrative and booking operations.

---

## 🌟 Features

- **Static Template Engine**: Custom static HTML homepage (`index.html`) rendered via Django templates.
- **Menu REST API**: Full CRUD capabilities for menu items (`/api/menu/` and `/api/menu/<id>`).
- **Table Booking REST API**: Full CRUD capabilities for table reservations (`/api/bookings/` and `/api/bookings/<id>`).
- **User Registration**: Self-service user signup endpoint (`/api/registration/`).
- **Token Authentication**: Secure Token Obtainment endpoint (`/api/token/`) and HTTP Bearer/Token header authentication.
- **Custom Permissions**: Anonymous users have read-only access to menu items; authenticated users can perform state mutations and access bookings.
- **Pagination & Search**: Built-in pagination and search filtering on menu endpoints.
- **Database Agnostic**: MySQL 8.0 support with environment variable isolation, featuring SQLite fallback for local test runners.
- **Automated Unit Test Suite**: 12 passing test cases in `restaurant/tests/` testing models, APIs, permissions, and authentication.

---

## 🛠 Technology Stack

- **Backend Framework**: Python 3.9+, Django 4.2+
- **REST Framework**: Django REST Framework (DRF) 3.14+
- **Authentication**: Djoser 2.2+, DRF `TokenAuthentication`
- **Database**: MySQL 8.0+ / SQLite 3
- **Database Driver**: PyMySQL / `mysqlclient`
- **Frontend / Templating**: Django Template Engine, HTML5, CSS3
- **Environment Management**: `python-dotenv`
- **Testing**: Django `TestCase`, DRF `APIClient`

---

## 📁 Project Structure

```text
Little Lemon Web Application/
├── manage.py                   # Django CLI administrative utility
├── .env                        # Private environment variables (DB credentials, secret key)
├── .env.example                # Template for environment variables
├── .gitignore                  # Git tracking exclusion rules
├── requirements.txt            # Project dependencies
├── README.md                   # Repository documentation & API guide
├── Readme.txt                  # Coursera submission endpoint mapping file
├── littlelemon/                # Project Root Package
│   ├── __init__.py             # PyMySQL initialization adapter
│   ├── asgi.py                 # ASGI entrypoint for async deployment
│   ├── settings.py             # Centralized settings (DRF, Auth, Database, Static)
│   ├── urls.py                 # Core URL routing dictionary
│   └── wsgi.py                 # WSGI application entrypoint
├── restaurant/                 # Primary Business Application
│   ├── admin.py                # Django Admin portal model registration
│   ├── apps.py                 # Application configuration
│   ├── models.py               # Database entities (Menu & Booking)
│   ├── pagination.py           # Custom PageNumberPagination logic
│   ├── permissions.py          # Custom permission classes (IsAdminOrReadOnly)
│   ├── serializers.py          # DRF serializers & field validations
│   ├── urls.py                 # Restaurant app endpoint routes
│   ├── views.py                # Class-Based Views (CBVs) & template views
│   └── tests/                  # Automated Unit Test Suite
│       ├── test_models.py      # Menu & Booking model unit tests
│       ├── test_views.py       # API view endpoint & status code tests
│       └── test_auth.py        # User registration & token auth tests
├── templates/
│   └── index.html              # Static HTML landing page served by Django
└── static/
    ├── css/
    │   └── style.css           # Custom CSS design system
    └── img/
        └── logo.png            # Little Lemon logo asset
```

---

## 💻 Installation Steps

### 1. Clone the Repository
```bash
git clone https://github.com/your-username/little-lemon-backend-capstone.git
cd little-lemon-backend-capstone
```

### 2. Create and Activate Virtual Environment
```bash
python3 -m venv venv
source venv/bin/activate    # On macOS/Linux
# or: venv\Scripts\activate # On Windows
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

---

## 🔑 Environment Variables

Copy `.env.example` to create `.env`:

```bash
cp .env.example .env
```

Configured `.env` file structure:
```ini
SECRET_KEY=django-insecure-little-lemon-capstone-secret-key-production-change-me
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1

# MySQL Configuration (Set DB_ENGINE to django.db.backends.mysql for MySQL)
DB_ENGINE=django.db.backends.sqlite3
DB_NAME=db.sqlite3
DB_USER=root
DB_PASSWORD=rootpassword
DB_HOST=127.0.0.1
DB_PORT=3306
```

---

## 🗄 Database Configuration

### MySQL Configuration
1. Open MySQL terminal and execute:
```sql
CREATE DATABASE IF NOT EXISTS littlelemon CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
```
2. Update `.env` to select `DB_ENGINE=django.db.backends.mysql` and set your MySQL user credentials.

---

## ⚙️ Migration Commands

Run the following commands to initialize database tables:

```bash
python manage.py makemigrations
python manage.py migrate
```

Create a superuser for Django Admin portal access:
```bash
python manage.py createsuperuser
```

---

## 🏃 Run Commands

### Start Development Server
```bash
python manage.py runserver
```

App Access URLs:
- **Homepage (Static HTML)**: `http://127.0.0.1:8000/`
- **Admin Portal**: `http://127.0.0.1:8000/admin/`
- **Menu API**: `http://127.0.0.1:8000/api/menu/`
- **Bookings API**: `http://127.0.0.1:8000/api/bookings/`

---

## 📡 API Documentation

| HTTP Method | Endpoint | Access Level | Description |
| :--- | :--- | :--- | :--- |
| `GET` | `/` | Public | Serves static HTML homepage |
| `GET` | `/api/menu/` | Public | List menu items (Paginated) |
| `POST` | `/api/menu/` | Authenticated | Create a new menu item |
| `GET` | `/api/menu/<id>/` | Public | Retrieve single menu item |
| `PUT` / `PATCH` | `/api/menu/<id>/` | Authenticated | Update a menu item |
| `DELETE` | `/api/menu/<id>/` | Authenticated | Delete a menu item |
| `GET` | `/api/bookings/` | Authenticated | List table bookings |
| `POST` | `/api/bookings/` | Authenticated | Create a table reservation |
| `GET` | `/api/bookings/<id>/` | Authenticated | Retrieve booking detail |
| `PUT` / `PATCH` | `/api/bookings/<id>/` | Authenticated | Update booking detail |
| `DELETE` | `/api/bookings/<id>/` | Authenticated | Delete booking |
| `POST` | `/api/registration/` | Public | Register new user account |
| `POST` | `/api/token/` | Public | Obtain Auth Token for user login |

---

## 🔐 Authentication

Authentication is powered by **Django REST Framework TokenAuthentication** and **Djoser**.

- **Obtaining a Token**: Send `POST` to `/api/token/` with `username` and `password`.
- **Authenticating Requests**: Include the returned token in the HTTP Authorization header:
  ```http
  Authorization: Token <your_token_key>
  ```

---

## 🧪 Unit Testing

Run the automated test suite covering models, views, registration, permissions, and authentication tokens:

```bash
python manage.py test
```

### Output:
```text
Found 12 test(s).
System check identified no issues (0 silenced).
............
----------------------------------------------------------------------
Ran 12 tests in 1.488s

OK
```

---

## 📬 Insomnia Testing Guide

### 1. User Registration (`POST /api/registration/`)
- **URL**: `http://127.0.0.1:8000/api/registration/`
- **Header**: `Content-Type: application/json`
- **Body**:
```json
{
  "username": "john_doe",
  "email": "john@example.com",
  "password": "Password123!"
}
```
- **Expected Status**: `201 Created`

---

### 2. User Login / Obtain Token (`POST /api/token/`)
- **URL**: `http://127.0.0.1:8000/api/token/`
- **Header**: `Content-Type: application/json`
- **Body**:
```json
{
  "username": "john_doe",
  "password": "Password123!"
}
```
- **Expected Status**: `200 OK`
- **Response**: `{"token": "e6a20b78491c49b068897587f7149a46356c9a41"}`

---

### 3. List Menu Items (`GET /api/menu/`)
- **URL**: `http://127.0.0.1:8000/api/menu/`
- **Header**: None required
- **Expected Status**: `200 OK`

---

### 4. Create Booking (`POST /api/bookings/`)
- **URL**: `http://127.0.0.1:8000/api/bookings/`
- **Headers**:
  - `Content-Type: application/json`
  - `Authorization: Token e6a20b78491c49b068897587f7149a46356c9a41`
- **Body**:
```json
{
  "name": "Sarah Connor",
  "no_of_guests": 4,
  "booking_date": "2026-08-15T20:00:00Z"
}
```
- **Expected Status**: `201 Created`

---

## 🖼 Screenshots

*(Place screenshot images of web application, API responses, and Insomnia test runs here)*

- **Homepage UI**: `docs/screenshots/homepage.png`
- **Menu API Endpoint**: `docs/screenshots/menu_api.png`
- **Insomnia Test Execution**: `docs/screenshots/insomnia_tests.png`

---

## 👤 Author

- **Meta Back-End Developer Capstone Candidate**: Kundan Singh
- **Course**: Meta Back-End Developer Professional Certificate (Coursera)
