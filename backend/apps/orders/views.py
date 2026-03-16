from rest_framework import status, permissions
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from rest_framework.generics import ListAPIView
from django.shortcuts import get_object_or_404
from django.conf import settings
import paypalrestsdk

from .models import Order
from .serializers import OrderSerializer
from apps.services.models import Service

# Configure PayPal
paypalrestsdk.configure({
    "mode": settings.PAYPAL_MODE,
    "client_id": settings.PAYPAL_CLIENT_ID,
    "client_secret": settings.PAYPAL_CLIENT_SECRET
})


@api_view(['POST'])
@permission_classes([permissions.IsAuthenticated])
def create_order_view(request):
    """
    Create an order with PayPal transaction details.
    Expected data:
    {
        "service_id": 1,
        "paypal_transaction_id": "transaction123",
        "price_paid": 99.99
    }
    """
    try:
        service_id = request.data.get('service_id')
        paypal_transaction_id = request.data.get('paypal_transaction_id')
        price_paid = request.data.get('price_paid')
        
        if not all([service_id, paypal_transaction_id, price_paid]):
            return Response(
                {"error": "Missing required fields"},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        service = get_object_or_404(Service, id=service_id)
        
        # Check if transaction already exists
        if Order.objects.filter(paypal_transaction_id=paypal_transaction_id).exists():
            return Response(
                {"error": "This transaction has already been processed"},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        # Create order
        order = Order.objects.create(
            buyer=request.user,
            service=service,
            paypal_transaction_id=paypal_transaction_id,
            price_paid=price_paid,
            status='Completed'
        )
        
        serializer = OrderSerializer(order)
        return Response(serializer.data, status=status.HTTP_201_CREATED)
        
    except Exception as e:
        return Response(
            {"error": str(e)},
            status=status.HTTP_400_BAD_REQUEST
        )


class UserOrderHistoryView(ListAPIView):
    """Get order history for the current logged in user"""
    serializer_class = OrderSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    def get_queryset(self):
        return Order.objects.filter(buyer=self.request.user)
