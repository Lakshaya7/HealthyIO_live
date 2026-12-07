from django.conf import settings

def google_auth(request):
    """
    Context processor to make Google auth data available in all templates.
    Returns Google client ID if GOOGLE_CLIENT_ID is set.
    """
    client_id = getattr(settings, 'GOOGLE_CLIENT_ID', None)
    return {
        'GOOGLE_CLIENT_ID': client_id,
    }
