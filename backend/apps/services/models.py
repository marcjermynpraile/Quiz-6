from django.db import models
from django.core.validators import MinValueValidator


class Service(models.Model):
    seller = models.ForeignKey('users.CustomUser', on_delete=models.CASCADE, related_name='services')
    service_name = models.CharField(max_length=255)
    description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2, validators=[MinValueValidator(0)])
    duration_of_service = models.CharField(max_length=100, help_text="e.g., 2 hours, 1 week, etc.")
    sample_image = models.ImageField(upload_to='services/%Y/%m/%d/', blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    is_active = models.BooleanField(default=True)
    
    class Meta:
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.service_name} by {self.seller.username}"
