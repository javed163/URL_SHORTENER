from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import HttpResponseRedirect, JsonResponse
from django.db.models import Q
from django.utils import timezone
from datetime import timedelta
import json

from .models import ShortURL, URLClick
from .forms import UserRegisterForm, URLShortenForm
from .utils import get_client_info


def home(request):
    """Home page view"""
    context = {}

    if request.user.is_authenticated:
        recent_urls = ShortURL.objects.filter(user=request.user)[:5]
        context['recent_urls'] = recent_urls

    return render(request, 'index.html', context)


def redirect_url(request, short_key):
    """Redirect short URL to original URL"""
    try:
        # Find the URL by short_key or custom_key
        short_url = ShortURL.objects.get(
            Q(short_key=short_key) | Q(custom_key=short_key),
            is_active=True
        )

        # Check if URL is expired
        if short_url.is_expired():
            return render(request, '404.html', {
                'message': 'This URL has expired.',
                'short_key': short_key
            }, status=410)

        # Log the click
        ip_address, user_agent, referrer = get_client_info(request)

        URLClick.objects.create(
            short_url=short_url,
            ip_address=ip_address,
            user_agent=user_agent,
            referrer=referrer
        )

        # Update click count and last accessed time
        short_url.click_count += 1
        short_url.last_accessed = timezone.now()
        short_url.save()

        return HttpResponseRedirect(short_url.original_url)

    except ShortURL.DoesNotExist:
        return render(request, '404.html', {
            'message': 'URL not found.',
            'short_key': short_key
        }, status=404)


@login_required
def dashboard(request):
    """User dashboard showing all URLs"""
    user_urls = ShortURL.objects.filter(user=request.user)

    context = {
        'urls': user_urls,
        'total_urls': user_urls.count(),
        'total_clicks': sum(url.click_count for url in user_urls),
        'active_urls': user_urls.filter(is_active=True).count(),
    }

    return render(request, 'dashboard.html', context)


@login_required
def shorten_url(request):
    """Create a new short URL"""
    if request.method == 'POST':
        form = URLShortenForm(request.POST)
        if form.is_valid():
            short_url = form.save(commit=False)
            short_url.user = request.user

            expires_in_days = form.cleaned_data.get('expires_in_days', 365)
            short_url.expires_at = timezone.now() + timedelta(days=expires_in_days)

            short_url.save()

            messages.success(
                request,
                f'URL shortened successfully! Your short URL is: {short_url.get_short_url()}'
            )
            return redirect('dashboard')
    else:
        form = URLShortenForm()

    return render(request, 'shorten.html', {'form': form})


@login_required
def analytics(request, pk):
    """View analytics for a specific URL"""
    short_url = get_object_or_404(ShortURL, pk=pk, user=request.user)
    clicks = short_url.clicks.all()

    context = {
        'short_url': short_url,
        'clicks': clicks,
    }

    return render(request, 'analytics.html', context)


def register(request):
    """User registration view"""
    if request.method == 'POST':
        form = UserRegisterForm(request.POST)
        if form.is_valid():
            form.save()
            username = form.cleaned_data.get('username')
            messages.success(request, f'Account created for {username}! You can now log in.')
            return redirect('login')
    else:
        form = UserRegisterForm()

    return render(request, 'auth/register.html', {'form': form})


@login_required
def edit_url(request, pk):
    """Edit a short URL"""
    short_url = get_object_or_404(ShortURL, pk=pk, user=request.user)
    if request.method == 'POST':
        form = URLShortenForm(request.POST, instance=short_url)
        if form.is_valid():
            form.save()
            messages.success(request, 'URL updated successfully!')
            return redirect('dashboard')
    else:
        form = URLShortenForm(instance=short_url)
    return render(request, 'shorten.html', {'form': form})


@login_required
def delete_url(request, pk):
    """Delete a short URL"""
    short_url = get_object_or_404(ShortURL, pk=pk, user=request.user)
    if request.method == 'POST':
        short_url.delete()
        messages.success(request, 'URL deleted successfully!')
        return redirect('dashboard')
    return render(request, 'confirm_delete.html', {'object': short_url})


@login_required
def api_shorten(request):
    """API endpoint for shortening URLs"""
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            form = URLShortenForm(data)
            if form.is_valid():
                short_url = form.save(commit=False)
                short_url.user = request.user
                short_url.save()
                return JsonResponse({'success': True, 'short_url': short_url.get_short_url()})
            return JsonResponse({'success': False, 'errors': form.errors}, status=400)
        except Exception as e:
            return JsonResponse({'success': False, 'error': str(e)}, status=400)
    return JsonResponse({'success': False}, status=405)


def api_urls(request):
    """API endpoint for retrieving URLs"""
    if request.user.is_authenticated:
        urls = ShortURL.objects.filter(user=request.user).values('id', 'short_key', 'original_url', 'click_count')
        return JsonResponse({'urls': list(urls)})
    return JsonResponse({'success': False}, status=401)
