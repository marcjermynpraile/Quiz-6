from rest_framework import serializers
from .models import Order


class OrderSerializer(serializers.ModelSerializer):
    buyer_username = serializers.CharField(source='buyer.username', read_only=True)
    service_name = serializers.CharField(source='service.service_name', read_only=True)
    seller_username = serializers.CharField(source='service.seller.username', read_only=True)
    
    class Meta:
        model = Order
        fields = [
            'id', 'buyer', 'buyer_username', 'service', 'service_name',
            'seller_username', 'paypal_transaction_id', 'price_paid',
            'date_purchased', 'status'
        ]
        read_only_fields = ['id', 'buyer', 'date_purchased']
