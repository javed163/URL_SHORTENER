from django.contrib import admin
from .models import ShortURL, URLClick


@admin.register(ShortURL)
class ShortURLAdmin(admin.ModelAdmin):
    list_display = ('short_key', 'original_url_truncated', 'user', 'click_count', 'created_at', 'is_active')
    list_filter = ('is_active', 'created_at', 'user')
    search_fields = ('short_key', 'original_url', 'user__username')
    readonly_fields = ('click_count', 'last_accessed')
    
    def original_url_truncated(self, obj):
        return obj.original_url[:50] + '...' if len(obj.original_url) > 50 else obj.original_url
    original_url_truncated.short_description = 'Original URL'


@admin.register(URLClick)
class URLClickAdmin(admin.ModelAdmin):
    list_display = ('short_url', 'clicked_at', 'ip_address')
    list_filter = ('clicked_at',)
    search_fields = ('short_url__short_key', 'ip_address')
    readonly_fields = ('clicked_at',)