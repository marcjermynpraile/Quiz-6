from rest_framework import status, permissions
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from rest_framework.generics import ListAPIView, RetrieveUpdateDestroyAPIView
from django.shortcuts import get_object_or_404
from django.contrib.auth import get_user_model
import uuid

from .models import SellerApplication
from .serializers import SellerApplicationSerializer

User = get_user_model()


@api_view(['POST'])
@permission_classes([permissions.IsAuthenticated])
def submit_application_view(request):
    """User submits a seller application"""
    user = request.user
    
    # Check if application already exists
    if hasattr(user, 'seller_application'):
        return Response(
            {"error": "You have already submitted an application"},
            status=status.HTTP_400_BAD_REQUEST
        )
    
    # Create application
    application = SellerApplication.objects.create(
        user=user,
        status='Pending'
    )
    serializer = SellerApplicationSerializer(application)
    return Response(serializer.data, status=status.HTTP_201_CREATED)


class ListApplicationView(ListAPIView):
    """List all seller applications (Admin only)"""
    queryset = SellerApplication.objects.all()
    serializer_class = SellerApplicationSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    def get_queryset(self):
        # Only admins can list applications
        if self.request.user.role != 'Admin':
            return SellerApplication.objects.none()
        return SellerApplication.objects.all()


@api_view(['POST'])
@permission_classes([permissions.IsAuthenticated])
def approve_application_view(request, pk):
    """Admin approves a seller application"""
    if request.user.role != 'Admin':
        return Response(
            {"error": "Only admins can approve applications"},
            status=status.HTTP_403_FORBIDDEN
        )
    
    application = get_object_or_404(SellerApplication, pk=pk)
    application.status = 'Approved'
    
    # Assign merchant_id to user
    user = application.user
    if not user.merchant_id:
        user.merchant_id = f"MERCHANT_{uuid.uuid4().hex[:12].upper()}"
        user.role = 'Seller'
        user.save()
    
    application.save()
    serializer = SellerApplicationSerializer(application)
    return Response(serializer.data)


@api_view(['POST'])
@permission_classes([permissions.IsAuthenticated])
def decline_application_view(request, pk):
    """Admin declines a seller application"""
    if request.user.role != 'Admin':
        return Response(
            {"error": "Only admins can decline applications"},
            status=status.HTTP_403_FORBIDDEN
        )
    
    application = get_object_or_404(SellerApplication, pk=pk)
    decline_reason = request.data.get('decline_reason', '')
    
    application.status = 'Declined'
    application.decline_reason = decline_reason
    application.save()
    
    serializer = SellerApplicationSerializer(application)
    return Response(serializer.data)
