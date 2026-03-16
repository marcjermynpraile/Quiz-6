from django.contrib import admin
from .models import Service


@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ['service_name', 'seller', 'price', 'is_active', 'created_at']
    list_filter = ['is_active', 'created_at', 'seller']
    search_fields = ['service_name', 'seller__username', 'description']
    readonly_fields = ['created_at', 'updated_at']
