# Django URL Shortener - System Architecture

The system architecture

┌─────────────────────────────────────────────────────────────┐
│                     CLIENT LAYER (Browser)                  │
│          (HTML/CSS/Bootstrap + JavaScript)                  │
└──────────────────────────┬──────────────────────────────────┘
                           │ HTTP Requests/Responses
                           ▼
┌─────────────────────────────────────────────────────────────┐
│                    PRESENTATION LAYER                       │
│  - Django Templates (base.html, index.html, dashboard.html)  │
│  - Form Rendering (crispy-forms + Bootstrap 5)              │
│  - Static Assets (CSS, JavaScript, Images)                  │
└──────────────────────────┬──────────────────────────────────┘
                           │
                           ▼
┌─────────────────────────────────────────────────────────────┐
│                   URL ROUTING LAYER                         │
│  urlshortener/urls.py → Routes requests to views            │
│  authentation/urls.py → API endpoints routing               │
└──────────────────────────┬──────────────────────────────────┘
                           │
                           ▼
┌─────────────────────────────────────────────────────────────┐
│                   BUSINESS LOGIC LAYER                      │
│  authentation/views.py:                                     │
│  ├── home() - Homepage                                      │
│  ├── redirect_url() - Redirect short URLs                   │
│  ├── dashboard() - Show user URLs                           │
│  ├── shorten_url() - Create short URL                       │
│  ├── analytics() - View click analytics                     │
│  ├── register() - User registration                         │
│  ├── edit_url() - Modify short URLs                         │
│  ├── delete_url() - Remove short URLs                       │
│  ├── api_shorten() - API endpoint for shortening            │
│  └── api_urls() - API endpoint for listing URLs             │
└──────────────────────────┬──────────────────────────────────┘
                           │
                           ▼
┌─────────────────────────────────────────────────────────────┐
│                   FORM VALIDATION LAYER                     │
│  authentation/forms.py:                                     │
│  ├── UserRegisterForm - User registration form              │
│  └── URLShortenForm - URL shortening form                   │
└──────────────────────────┬──────────────────────────────────┘
                           │
                           ▼
┌─────────────────────────────────────────────────────────────┐
│                    UTILITY LAYER                            │
│  authentation/utils.py:                                     │
│  └── get_client_info() - Extract client information         │
└──────────────────────────┬──────────────────────────────────┘
                           │
                           ▼
┌─────────────────────────────────────────────────────────────┐
│                     DATA LAYER                              │
│  authentation/models.py:                                    │
│  ├── ShortURL Model - Store shortened URLs                  │
│  └── URLClick Model - Track clicks                          │
└──────────────────────────┬──────────────────────────────────┘
                           │ ORM Queries
                           ▼
┌─────────────────────────────────────────────────────────────┐
│                   DATABASE LAYER                            │
│  SQLite (Development)             │
│  ├── users table (Django auth)                              │
│  ├── authentation_shorturl table                            │
│  └── authentation_urlclick table                            │
└─────────────────────────────────────────────────────────────┘

**Technology Stack**:
- HTML5
- Bootstrap 5
- CSS3
- Vanilla JavaScript
- Font Awesome icons

### Implemented
✅ User authentication
✅ Login-required decorators
✅ CSRF protection
✅ URL validation
✅ SQL injection prevention (ORM)
 