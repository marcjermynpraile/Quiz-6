from django.contrib import admin
from .models import CustomUser


@admin.register(CustomUser)
class CustomUserAdmin(admin.ModelAdmin):
    list_display = ['username', 'email', 'role', 'merchant_id', 'created_at']
    list_filter = ['role', 'created_at']
    search_fields = ['username', 'email', 'merchant_id']
    fieldsets = (
        (None, {'fields': ('username', 'password')}),
        ('Personal Info', {'fields': ('first_name', 'last_name', 'email', 'phone_number')}),
        ('Location & Profile', {'fields': ('location', 'gender')}),
        ('Seller Info', {'fields': ('merchant_id',)}),
        ('Role & Permissions', {'fields': ('role', 'is_staff', 'is_superuser')}),
        ('Important Dates', {'fields': ('last_login', 'date_joined')}),
    )
