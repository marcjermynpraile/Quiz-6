from django.db import models


class SellerApplication(models.Model):
    STATUS_CHOICES = (
        ('Pending', 'Pending'),
        ('Approved', 'Approved'),
        ('Declined', 'Declined'),
    )
    
    user = models.OneToOneField('users.CustomUser', on_delete=models.CASCADE, related_name='seller_application')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Pending')
    decline_reason = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.user.username} - {self.status}"
