def get_client_info(request):
    ip_address = request.META.get('REMOTE_ADDR')

    user_agent = request.META.get('HTTP_USER_AGENT', '')

    referrer = request.META.get('HTTP_REFERER', '')

    # Handle X-Forwarded-For header for proxy
    x_forwarded_for = request.META.get('HTTP_X_FORWARDED_FOR')
    if x_forwarded_for:
        ip_address = x_forwarded_for.split(',')[0].strip()

        
    return ip_address, user_agent, referrer
