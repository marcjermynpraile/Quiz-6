from rest_framework import serializers
from .models import SellerApplication


class SellerApplicationSerializer(serializers.ModelSerializer):
    user_details = serializers.SerializerMethodField()
    
    class Meta:
        model = SellerApplication
        fields = ['id', 'user', 'user_details', 'status', 'decline_reason', 'created_at', 'updated_at']
        read_only_fields = ['id', 'created_at', 'updated_at']
    
    def get_user_details(self, obj):
        from apps.users.serializers import UserSerializer
        return UserSerializer(obj.user).data
