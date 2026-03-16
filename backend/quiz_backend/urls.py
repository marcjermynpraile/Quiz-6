"""
URL configuration for quiz_backend project.
"""
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from rest_framework.decorators import api_view
from rest_framework.response import Response

@api_view(['GET'])
def api_root(request):
    """API Root - Welcome endpoint"""
    return Response({
        "message": "Welcome to Quiz Service Backend API",
        "version": "1.0.0",
        "endpoints": {
            "users": "GET/POST http://localhost:8000/api/v1/users/",
            "applications": "GET/POST http://localhost:8000/api/v1/applications/",
            "services": "GET/POST http://localhost:8000/api/v1/services/",
            "orders": "GET/POST http://localhost:8000/api/v1/orders/",
            "chat": "POST http://localhost:8000/api/v1/chat/",
            "admin": "http://localhost:8000/admin/",
            "routes": "GET http://localhost:8000/api/v1/routes/"
        },
        "documentation": {
            "register": "POST /api/v1/users/register/",
            "login": "POST /api/v1/users/login/",
            "profile": "GET /api/v1/users/profile/",
            "apply_seller": "POST /api/v1/applications/apply/",
            "list_services": "GET /api/v1/services/list/",
            "create_service": "POST /api/v1/services/manage/",
            "create_order": "POST /api/v1/orders/create/",
            "order_history": "GET /api/v1/orders/history/",
            "chat_ai": "POST /api/v1/chat/ask/",
            "get_all_routes": "GET /api/v1/routes/"
        }
    })

@api_view(['GET'])
def get_routes(request):
    """Get all available API routes with detailed documentation"""
    
    routes_data = [
        {
            "module": "Authentication",
            "endpoints": [
                {
                    "name": "User Login",
                    "url": "/api/v1/users/login/",
                    "method": "POST",
                    "description": "Login with username and password, returns JWT tokens",
                    "authentication_required": False,
                    "role_required": "None",
                    "sample_request": {
                        "username": "john_doe",
                        "password": "secure_pass123"
                    },
                    "sample_response": {
                        "access": "eyJ0eXAiOiJKV1QiLC...",
                        "refresh": "eyJ0eXAiOiJKV1QiLC..."
                    }
                },
                {
                    "name": "Refresh Token",
                    "url": "/api/v1/users/login/refresh/",
                    "method": "POST",
                    "description": "Refresh expired JWT token",
                    "authentication_required": False,
                    "role_required": "None",
                    "sample_request": {
                        "refresh": "refresh_token_string"
                    }
                },
                {
                    "name": "User Registration",
                    "url": "/api/v1/users/register/",
                    "method": "POST",
                    "description": "Register new user account",
                    "authentication_required": False,
                    "role_required": "None",
                    "sample_request": {
                        "username": "john_doe",
                        "email": "john@example.com",
                        "password": "secure_pass123",
                        "password2": "secure_pass123",
                        "first_name": "John",
                        "last_name": "Doe",
                        "phone_number": "1234567890",
                        "role": "User"
                    }
                }
            ]
        },
        {
            "module": "User Profile",
            "endpoints": [
                {
                    "name": "Get User Profile",
                    "url": "/api/v1/users/profile/",
                    "method": "GET",
                    "description": "Get current logged-in user profile",
                    "authentication_required": True,
                    "role_required": "Any"
                },
                {
                    "name": "List All Users",
                    "url": "/api/v1/users/admin/users/",
                    "method": "GET",
                    "description": "List all users in the system",
                    "authentication_required": True,
                    "role_required": "Admin"
                }
            ]
        },
        {
            "module": "Seller Applications",
            "endpoints": [
                {
                    "name": "Submit Seller Application",
                    "url": "/api/v1/applications/apply/",
                    "method": "POST",
                    "description": "Submit application to become a seller",
                    "authentication_required": True,
                    "role_required": "User",
                    "sample_response": {
                        "id": 1,
                        "user": 123,
                        "status": "Pending",
                        "created_at": "2024-03-16T10:00:00Z"
                    }
                },
                {
                    "name": "List Applications",
                    "url": "/api/v1/applications/list/",
                    "method": "GET",
                    "description": "List all seller applications (Admin only)",
                    "authentication_required": True,
                    "role_required": "Admin"
                },
                {
                    "name": "Approve Application",
                    "url": "/api/v1/applications/<id>/approve/",
                    "method": "POST",
                    "description": "Approve a seller application (Admin only)",
                    "authentication_required": True,
                    "role_required": "Admin",
                    "sample_request": {}
                },
                {
                    "name": "Decline Application",
                    "url": "/api/v1/applications/<id>/decline/",
                    "method": "POST",
                    "description": "Decline a seller application (Admin only)",
                    "authentication_required": True,
                    "role_required": "Admin",
                    "sample_request": {
                        "decline_reason": "Does not meet requirements"
                    }
                }
            ]
        },
        {
            "module": "Services",
            "endpoints": [
                {
                    "name": "List All Services",
                    "url": "/api/v1/services/list/",
                    "method": "GET",
                    "description": "Get all public services",
                    "authentication_required": False,
                    "role_required": "None"
                },
                {
                    "name": "Get Service Details",
                    "url": "/api/v1/services/<id>/",
                    "method": "GET",
                    "description": "Get specific service details",
                    "authentication_required": False,
                    "role_required": "None"
                },
                {
                    "name": "Get My Services",
                    "url": "/api/v1/services/manage/",
                    "method": "GET",
                    "description": "Get seller's own services",
                    "authentication_required": True,
                    "role_required": "Seller"
                },
                {
                    "name": "Create Service",
                    "url": "/api/v1/services/manage/",
                    "method": "POST",
                    "description": "Create new service (Seller only)",
                    "authentication_required": True,
                    "role_required": "Seller",
                    "sample_request": {
                        "service_name": "Web Development",
                        "description": "Professional web development services",
                        "price": "500.00",
                        "duration_of_service": "2 weeks",
                        "sample_image": "file_upload (optional)"
                    }
                },
                {
                    "name": "Update Service",
                    "url": "/api/v1/services/manage/<id>/",
                    "method": "PUT/PATCH",
                    "description": "Update service details (Seller only)",
                    "authentication_required": True,
                    "role_required": "Seller"
                },
                {
                    "name": "Delete Service",
                    "url": "/api/v1/services/manage/<id>/",
                    "method": "DELETE",
                    "description": "Delete service (Seller only)",
                    "authentication_required": True,
                    "role_required": "Seller"
                }
            ]
        },
        {
            "module": "Orders & Payments",
            "endpoints": [
                {
                    "name": "Create Order",
                    "url": "/api/v1/orders/create/",
                    "method": "POST",
                    "description": "Create order after PayPal payment",
                    "authentication_required": True,
                    "role_required": "Any",
                    "sample_request": {
                        "service_id": 1,
                        "paypal_transaction_id": "TXN12345678",
                        "price_paid": "500.00"
                    }
                },
                {
                    "name": "Get Order History",
                    "url": "/api/v1/orders/history/",
                    "method": "GET",
                    "description": "Get user's order history",
                    "authentication_required": True,
                    "role_required": "Any"
                }
            ]
        },
        {
            "module": "AI Chatbot",
            "endpoints": [
                {
                    "name": "Chat with AI",
                    "url": "/api/v1/chat/ask/",
                    "method": "POST",
                    "description": "Chat with AI chatbot powered by Google Generative AI",
                    "authentication_required": False,
                    "role_required": "None",
                    "sample_request": {
                        "message": "What services are available?"
                    },
                    "sample_response": {
                        "message": "What services are available?",
                        "response": "We offer various services including..."
                    }
                }
            ]
        }
    ]
    
    return Response({
        "api_version": "1.0.0",
        "base_url": "http://localhost:8000/api/v1",
        "total_endpoints": sum(len(group["endpoints"]) for group in routes_data),
        "authentication_type": "JWT (JSON Web Tokens)",
        "token_lifetime": "24 hours",
        "refresh_lifetime": "7 days",
        "user_roles": ["User", "Seller", "Admin"],
        "routes": routes_data
    })

urlpatterns = [
    path('', api_root, name='api_root'),
    path('api/v1/routes/', get_routes, name='get_routes'),
    path('admin/', admin.site.urls),
    path('api/v1/users/', include('apps.users.urls')),
    path('api/v1/applications/', include('apps.applications.urls')),
    path('api/v1/services/', include('apps.services.urls')),
    path('api/v1/orders/', include('apps.orders.urls')),
    path('api/v1/chat/', include('apps.chat.urls')),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
