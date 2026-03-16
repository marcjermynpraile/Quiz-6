# Backend API Documentation

## Overview
This is a Django REST Framework backend for a service marketplace platform with seller applications, PayPal integration, and AI chatbot support.

## Project Structure

```
backend/
├── quiz_backend/          # Main project settings
│   ├── settings.py       # Django settings
│   ├── urls.py           # Base URL configuration
│   └── wsgi.py           # WSGI configuration
├── apps/
│   ├── users/            # User authentication & profiles
│   ├── applications/     # Seller application lifecycle
│   ├── services/         # Service CRUD operations
│   ├── orders/           # Order management & PayPal integration
│   └── chat/             # AI chatbot integration
├── media/                # User uploads (service images)
├── manage.py             # Django management script
├── requirements.txt      # Python dependencies
└── .env.example          # Environment variables template
```

## API Endpoints

### Root Endpoint
- `GET /` - Welcome page with API overview
- `GET /api/v1/routes/` - **Get all available routes with documentation**

### Users (`/api/v1/users/`)
- `POST /login/` - Login (JWT authentication)
- `POST /login/refresh/` - Refresh JWT token
- `POST /register/` - Register new user
- `GET /profile/` - Get current user profile
- `GET /admin/users/` - List all users (Admin only)

### Seller Applications (`/api/v1/applications/`)
- `POST /apply/` - Submit seller application
- `GET /list/` - List all applications (Admin only)
- `POST /<id>/approve/` - Approve application (Admin only)
- `POST /<id>/decline/` - Decline application (Admin only)

### Services (`/api/v1/services/`)
- `GET /list/` - List all public services
- `GET /<id>/` - Get service details
- `GET /manage/` - Get seller's services
- `POST /manage/` - Create new service (Seller only)
- `PUT /manage/<id>/` - Update service
- `PATCH /manage/<id>/` - Partially update service
- `DELETE /manage/<id>/` - Delete service

### Orders (`/api/v1/orders/`)
- `POST /create/` - Create order with PayPal transaction
- `GET /history/` - Get user's order history

### Chat (`/api/v1/chat/`)
- `POST /ask/` - Ask AI chatbot

## 🚀 Quick Start

### 1. Prerequisites
- Python 3.8+ installed
- Virtual environment (venv)
- Backend dependencies installed

### 2. API Documentation

**View all available routes and endpoints:**
```
GET http://localhost:8000/api/v1/routes/
```

This endpoint returns a complete list of all API endpoints with:
- Method (GET, POST, PUT, DELETE, etc.)
- Description
- Required authentication
- Required role/permissions
- Expected request body

**Root welcome page:**
```
GET http://localhost:8000/
```

### 2. Install Dependencies
\`\`\`bash
pip install -r requirements.txt
\`\`\`

### 3. Environment Configuration
Copy `.env.example` to `.env` and update with your values:
\`\`\`bash
cp .env.example .env
\`\`\`

### 4. Run Migrations
\`\`\`bash
python manage.py migrate
\`\`\`

### 5. Create Superuser (Admin)
\`\`\`bash
python manage.py createsuperuser
\`\`\`

### 6. Run Development Server
\`\`\`bash
python manage.py runserver
\`\`\`

Access admin panel: http://localhost:8000/admin/

## Models Overview

### CustomUser
- Extends Django's AbstractUser
- Fields: email, username, phone_number, first_name, last_name, location, gender, role, merchant_id
- Roles: Admin, Seller, User

### SellerApplication
- Tracks seller application status (Pending, Approved, Declined)
- Links user to application with status and decline reason

### Service
- Created by sellers
- Fields: service_name, description, price, duration_of_service, sample_image
- Supports image uploads to /media/services/

### Order
- Stores successful PayPal transactions
- Fields: buyer, service, paypal_transaction_id, price_paid, date_purchased
- Status: Completed, Pending, Failed

## Authentication

The backend uses JWT (JSON Web Tokens) for authentication:

1. **Register**: POST to `/api/v1/users/register/`
2. **Login**: POST to `/api/v1/users/login/` to get access and refresh tokens
3. **Use Token**: Include in request header: `Authorization: Bearer <access_token>`
4. **Refresh**: POST to `/api/v1/users/login/refresh/` when token expires

## PayPal Integration

The Orders app integrates with PayPal. To use:

1. Get your PayPal sandbox credentials from developer.paypal.com
2. Add to .env:
   - PAYPAL_CLIENT_ID
   - PAYPAL_CLIENT_SECRET
   - PAYPAL_MODE (sandbox for testing)

3. Frontend sends PayPal transaction ID after checkout
4. Backend creates Order record with transaction details

## Google Generative AI Integration

The Chat app uses Google's Generative AI for chatbot responses:

1. API key is configured in settings.py
2. Uses the `gemini-pro` model
3. Accessible at `/api/v1/chat/ask/`

## CORS Configuration

Frontend can access this backend from:
- http://localhost:3000
- http://127.0.0.1:3000

Add more origins in settings.py if needed.

## Admin Interface

Access Django admin at http://localhost:8000/admin/ to:
- Manage users and roles
- View/manage seller applications
- Monitor services and orders
- View order history

## File Upload

Service images are uploaded to `/media/services/` folder. Configure your web server to serve this directory in production.

## Dependencies

- Django 4.2.8
- Django REST Framework 3.14.0
- Django CORS Headers 4.3.1
- Simple JWT 5.3.2
- Pillow 10.1.0 (Image processing)
- PayPal REST SDK 1.13.1
- Google Generative AI 0.3.0
- python-decouple 3.8 (Environment variables)
- python-dotenv 1.0.0

## Production Deployment

Before deploying to production:

1. Set DEBUG=False in .env
2. Update SECRET_KEY to a secure random string
3. Configure a proper database (PostgreSQL recommended)
4. Set up proper ALLOWED_HOSTS
5. Use environment variables for all sensitive data
6. Enable HTTPS
7. Configure CSRF and CORS appropriately
8. Set up static files serving
9. Use a production WSGI server (Gunicorn, uWSGI)

## Troubleshooting

### Migrations failed
\`\`\`bash
python manage.py makemigrations
python manage.py migrate
\`\`\`

### Permission denied errors
Ensure user has appropriate role ('Admin', 'Seller', 'User')

### Image upload issues
Check MEDIA_ROOT permissions and ensure Pillow is installed

### PayPal errors
Verify API credentials in .env and that PAYPAL_MODE matches your credentials

## Support

For API documentation, visit http://localhost:8000/api/v1/ after starting the server.
