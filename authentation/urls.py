from django.urls import path
from . import views

urlpatterns = [
    # API endpoints
    path('api/shorten/', views.api_shorten, name='api_shorten'),
    path('api/urls/', views.api_urls, name='api_urls'),
]