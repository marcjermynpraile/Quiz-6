from rest_framework import status, permissions
from rest_framework.generics import ListAPIView, RetrieveAPIView, CreateAPIView, UpdateAPIView, DestroyAPIView
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from rest_framework.pagination import PageNumberPagination
from django.shortcuts import get_object_or_404

from .models import Service
from .serializers import ServiceSerializer


class ServiceListView(ListAPIView):
    """Get all public services"""
    queryset = Service.objects.filter(is_active=True)
    serializer_class = ServiceSerializer
    permission_classes = [permissions.AllowAny]
    pagination_class = PageNumberPagination


class ServiceDetailView(RetrieveAPIView):
    """Get a specific service detail"""
    queryset = Service.objects.filter(is_active=True)
    serializer_class = ServiceSerializer
    permission_classes = [permissions.AllowAny]


class SellerServiceManageView(ListAPIView):
    """Seller creates a new service"""
    serializer_class = ServiceSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    def get_queryset(self):
        return Service.objects.filter(seller=self.request.user)
    
    def post(self, request, *args, **kwargs):
        # Check if user is a seller
        if request.user.role not in ['Seller', 'Admin']:
            return Response(
                {"error": "Only sellers can create services"},
                status=status.HTTP_403_FORBIDDEN
            )
        
        data = request.data.copy()
        data['seller'] = request.user.id
        
        serializer = self.get_serializer(data=data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class SellerServiceDetailView(RetrieveAPIView):
    """Get, update, or delete a specific seller service"""
    serializer_class = ServiceSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    def get_queryset(self):
        return Service.objects.filter(seller=self.request.user)
    
    def put(self, request, pk):
        service = get_object_or_404(Service, pk=pk, seller=request.user)
        serializer = self.get_serializer(service, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    def patch(self, request, pk):
        service = get_object_or_404(Service, pk=pk, seller=request.user)
        serializer = self.get_serializer(service, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    def delete(self, request, pk):
        service = get_object_or_404(Service, pk=pk, seller=request.user)
        service.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
