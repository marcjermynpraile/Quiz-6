# API Testing Guide

## Using cURL

### Register User
\`\`\`bash
curl -X POST http://localhost:8000/api/v1/users/register/ \
  -H "Content-Type: application/json" \
  -d '{
    "username": "john_doe",
    "email": "john@example.com",
    "password": "secure_password_123",
    "password2": "secure_password_123",
    "first_name": "John",
    "last_name": "Doe",
    "phone_number": "1234567890",
    "role": "User"
  }'
\`\`\`

### Login User
\`\`\`bash
curl -X POST http://localhost:8000/api/v1/users/login/ \
  -H "Content-Type: application/json" \
  -d '{
    "username": "john_doe",
    "password": "secure_password_123"
  }'
\`\`\`

### Get User Profile
\`\`\`bash
curl -X GET http://localhost:8000/api/v1/users/profile/ \
  -H "Authorization: Bearer <access_token>"
\`\`\`

### Submit Seller Application
\`\`\`bash
curl -X POST http://localhost:8000/api/v1/applications/apply/ \
  -H "Authorization: Bearer <access_token>"
\`\`\`

### List Services
\`\`\`bash
curl http://localhost:8000/api/v1/services/list/
\`\`\`

### Create Service (Seller)
\`\`\`bash
curl -X POST http://localhost:8000/api/v1/services/manage/ \
  -H "Authorization: Bearer <access_token>" \
  -H "Content-Type: application/json" \
  -d '{
    "service_name": "Web Development",
    "description": "Professional web development services",
    "price": 500.00,
    "duration_of_service": "2 weeks"
  }'
\`\`\`

### Create Order
\`\`\`bash
curl -X POST http://localhost:8000/api/v1/orders/create/ \
  -H "Authorization: Bearer <access_token>" \
  -H "Content-Type: application/json" \
  -d '{
    "service_id": 1,
    "paypal_transaction_id": "TXN123456789",
    "price_paid": 500.00
  }'
\`\`\`

### Chat with AI
\`\`\`bash
curl -X POST http://localhost:8000/api/v1/chat/ask/ \
  -H "Content-Type: application/json" \
  -d '{
    "message": "What services are available?"
  }'
\`\`\`

## Using Postman

1. Import the collection (if available)
2. Set base URL: http://localhost:8000
3. For authenticated requests, use Bearer token in Authorization header

## Environment Variables for Testing

Store common values in Postman environment:
- base_url: http://localhost:8000
- access_token: (paste from login response)
- user_id: (your user ID)
- service_id: (existing service ID)

## Rate Limiting

Currently no rate limiting is enabled. Consider adding in production using django-ratelimit.
