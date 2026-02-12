# Django URL Shortener - Complete Documentation

A production-ready URL shortening service built with Django that includes user authentication, URL management, advanced analytics, and API endpoints.

## Features

### Core Features
✅ **User Authentication**
- User registration with email
- Login and logout functionality
- Secure password hashing
- Login-required protection for protected endpoints

✅ **URL Shortening**
- Automatic short key generation (6 characters, alphanumeric)
- Custom short key option
- URL validation and sanitization
- One-click copy to clipboard functionality

✅ **URL Management**
- View all created URLs in dashboard
- Edit existing short URLs
- Delete URLs
- Enable/disable URLs without deletion
- View creation date and time

✅ **Analytics & Tracking**
- Click count tracking
- Last accessed timestamp
- Client IP address logging
- User agent tracking
- Referrer tracking
- Individual click history

### Bonus Features
- Custom short URLs (vanity URLs)
- API for programmatic URL shortening
- API for retrieving user's URLs
- Click analytics per URL
- Expired URL handling

---

## Project Structure

```
URL Shortener/
├── db.sqlite3                    # SQLite database (development)
├── manage.py                     # Django management script
├── requirements.txt              # Python dependencies
├── .env                         # Environment variables (not in repo)
├── .env.example                 # Example environment file
│
├── urlshortener/                # Main Django project folder
│   ├── __init__.py
│   ├── settings.py              # Django configuration
│   ├── urls.py                  # Main URL routing
│   ├── asgi.py                  # ASGI config (production)
│   └── wsgi.py                  # WSGI config (production)
│
├── authentation/                # App for URL shortening & auth
│   ├── migrations/              # Database migrations
│   ├── __init__.py
│   ├── admin.py                 # Admin interface setup
│   ├── apps.py                  # App configuration
│   ├── forms.py                 # Django forms
│   ├── models.py                # Database models
│   ├── tests.py                 # Unit tests
│   ├── urls.py                  # App URL routing
│   ├── utils.py                 # Utility functions
│   └── views.py                 # View functions
│
├── templates/                   # HTML templates
│   ├── base.html                # Base template
│   ├── index.html               # Home page
│   ├── dashboard.html           # User dashboard
│   ├── shorten.html             # URL shortener form
│   ├── analytics.html           # Analytics view
│   ├── 404.html                 # Error page
│   └── auth/
│       ├── login.html           # Login page
│       └── register.html        # Registration page
│
├── static/                      # Static files
│   ├── css/                     # Custom CSS
│   ├── js/                      # Custom JavaScript
│   └── images/                  # Image assets
│
├── media/                       # User-uploaded files
│   └── qrcodes/                 # Generated QR codes
│
└── venv/                        # Virtual environment (excluded from git)
```

---

## Installation & Setup

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)
- Virtual environment tool (venv)

### Step 1: Clone the Repository
```bash
git clone <repository-url>
cd "URL Shortener"
```

### Step 2: Create Virtual Environment
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### Step 3: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 4: Setup Environment Variables
Create a `.env` file in the project root:

```env
# Django Settings
SECRET_KEY=your-secret-key-here
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1

# Database (for SQLite)
DB_ENGINE=django.db.backends.sqlite3
DB_NAME=db.sqlite3

# Base URL for short URLs
BASE_URL=http://localhost:8000

# Email Configuration (optional)
EMAIL_BACKEND=django.core.mail.backends.console.EmailBackend
```

### Step 5: Run Migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### Step 6: Create Superuser
```bash
python manage.py createsuperuser
# Follow prompts to create admin account
```

### Step 7: Collect Static Files (Production)
```bash
python manage.py collectstatic --noinput

### Common Issues

#### 1. "ModuleNotFoundError" when running manage.py
**Solution**:
```bash
# Activate virtual environment
venv\Scripts\activate

# Install dependencies again
pip install -r requirements.txt
```


### To check the admin pannel
username: javed
password: javed@12345

http://127.0.0.1:8000/admin
