from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone
from django.core.validators import URLValidator
import string
import random
from datetime import timedelta

# Create your models here.
def generate_short_key(length=6):
    """Generate a random short key using base62 encoding (0-9, a-z, A-Z)"""
    characters = string.ascii_letters + string.digits
    return ''.join(random.choice(characters) for _ in range(length))


class ShortURL(models.Model):
    """Model for storing shortened URLs"""
    original_url = models.URLField(max_length=2000, validators=[URLValidator()])
    short_key = models.CharField(max_length=20, unique=True, db_index=True)
    custom_key = models.CharField(max_length=20, blank=True, null=True, unique=True)
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='urls')
    created_at = models.DateTimeField(auto_now_add=True)
    expires_at = models.DateTimeField(blank=True, null=True)
    is_active = models.BooleanField(default=True)
    
    # Analytics fields
    click_count = models.IntegerField(default=0)
    last_accessed = models.DateTimeField(blank=True, null=True)
    
    class Meta:
        ordering = ['-created_at']
        
    def save(self, *args, **kwargs):
        """Generate short key if not provided"""
        if not self.short_key:
            if self.custom_key:
                self.short_key = self.custom_key
            else:
                # Generate unique short key
                while True:
                    key = generate_short_key()
                    if not ShortURL.objects.filter(short_key=key).exists():
                        self.short_key = key
                        break
        
        # Set expiration date if not provided (default: 1 year)
        if not self.expires_at:
            self.expires_at = timezone.now() + timedelta(days=365)
        
        super().save(*args, **kwargs)
    
    def is_expired(self):
        """Check if the URL has expired"""
        if self.expires_at:
            return timezone.now() > self.expires_at
        return False
    
    def increment_click_count(self):
        """Increment click count and update last accessed time"""
        self.click_count += 1
        self.last_accessed = timezone.now()
        self.save(update_fields=['click_count', 'last_accessed'])
    
    def get_short_url(self):
        """Get the complete short URL"""
        from django.conf import settings
        return f"{settings.BASE_URL}/r/{self.short_key}"
    
    def __str__(self):
        return f"{self.short_key} -> {self.original_url[:50]}..."


class URLClick(models.Model):
    """Model for tracking individual clicks on short URLs"""
    short_url = models.ForeignKey(ShortURL, on_delete=models.CASCADE, related_name='clicks')
    clicked_at = models.DateTimeField(auto_now_add=True)
    ip_address = models.GenericIPAddressField(blank=True, null=True)
    user_agent = models.TextField(blank=True, null=True)
    referrer = models.URLField(blank=True, null=True)
    
    class Meta:
        ordering = ['-clicked_at']
    
    def __str__(self):
        return f"Click on {self.short_url.short_key} at {self.clicked_at}"