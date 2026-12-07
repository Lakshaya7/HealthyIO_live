import os
from pathlib import Path
import dj_database_url
from django.core.exceptions import ImproperlyConfigured
from dotenv import load_dotenv

# Build paths inside the project like this: BASE_DIR / 'subdir'.
BASE_DIR = Path(__file__).resolve().parent.parent

# 1. Load environment variables from the project's .env file regardless of cwd
load_dotenv(BASE_DIR / '.env')

# 2. Force ignore system proxies (fixes Groq connection errors locally)
os.environ['NO_PROXY'] = '*'

# SECURITY WARNING: don't run with debug turned on in production!
# Defaults to True for local development; set DEBUG=False in production.
DEBUG = os.environ.get('DEBUG', 'True').lower() in ('1', 'true', 'yes')


def _env_list(name, default=None):
    """Parse a comma-separated environment variable into a list."""
    raw = os.environ.get(name, '')
    values = [item.strip() for item in raw.split(',') if item.strip()]
    return values or (default or [])


# SECURITY WARNING: keep the secret key used in production secret!
SECRET_KEY = os.environ.get('DJANGO_SECRET_KEY', '').strip()
if not SECRET_KEY:
    if DEBUG:
        SECRET_KEY = 'django-insecure-your-secret-key-here'
    else:
        raise ImproperlyConfigured(
            'DJANGO_SECRET_KEY must be set when DEBUG=False.'
        )

# Render/Railway provide the public hostname; '*' keeps first deploys working.
ALLOWED_HOSTS = _env_list('DJANGO_ALLOWED_HOSTS', ['*'])
CSRF_TRUSTED_ORIGINS = _env_list('DJANGO_CSRF_TRUSTED_ORIGINS')

# Application definition
INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    
    # Allauth required apps for Google Login
    'django.contrib.sites',
    'allauth',
    'allauth.account',
    'allauth.socialaccount',
    'allauth.socialaccount.providers.google',
    
    # Custom Apps
    'core',
]

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'whitenoise.middleware.WhiteNoiseMiddleware', # Whitenoise for static files online
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
    'allauth.account.middleware.AccountMiddleware', # Allauth middleware
]

ROOT_URLCONF = 'healthyio_project.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.debug',
                'django.template.context_processors.request', # Required by allauth
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
                'core.context_processors.google_auth',
            ],
        },
    },
]

WSGI_APPLICATION = 'healthyio_project.wsgi.application'

# Database
# Uses dj_database_url for PostgreSQL in production, falls back to SQLite locally
DATABASE_URL = os.environ.get('DATABASE_URL', '').strip()
if DATABASE_URL:
    DATABASES = {
        'default': dj_database_url.config(
            conn_max_age=600,
            conn_health_checks=True,
        )
    }
else:
    DATABASES = {
        'default': {
            'ENGINE': 'django.db.backends.sqlite3',
            'NAME': BASE_DIR / 'db.sqlite3',
        }
    }

# Password validation
AUTH_PASSWORD_VALIDATORS = [
    {'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator',},
    {'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator',},
    {'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator',},
    {'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator',},
]

# Internationalization
LANGUAGE_CODE = 'en-us'
TIME_ZONE = 'UTC'
USE_I18N = True
USE_TZ = True

# Static files (CSS, JavaScript, Images)
STATIC_URL = 'static/'
STATIC_ROOT = os.path.join(BASE_DIR, 'staticfiles')

# WhiteNoise serves compressed static files in production without a CDN.
if not DEBUG:
    STORAGES = {
        'default': {'BACKEND': 'django.core.files.storage.FileSystemStorage'},
        'staticfiles': {'BACKEND': 'whitenoise.storage.CompressedStaticFilesStorage'},
    }

# Default primary key field type
DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'

# --- GROQ AI ---
# Add your key to .env (https://console.groq.com/keys) to enable Healy,
# food analysis, ScripTy and AI health scoring.
GROQ_API_KEY = os.environ.get('GROQ_API_KEY', '').strip()
GROQ_MODEL = os.environ.get('GROQ_MODEL', 'openai/gpt-oss-120b')
GROQ_TIMEOUT = float(os.environ.get('GROQ_TIMEOUT', '30'))

# --- EMAIL / NOTIFICATIONS ---
EMAIL_HOST = os.environ.get('EMAIL_HOST', 'smtp.gmail.com')
EMAIL_PORT = int(os.environ.get('EMAIL_PORT', '587'))
EMAIL_USE_TLS = os.environ.get('EMAIL_USE_TLS', 'True').lower() in ('1', 'true', 'yes')
EMAIL_USE_SSL = os.environ.get('EMAIL_USE_SSL', 'False').lower() in ('1', 'true', 'yes')
if EMAIL_USE_SSL:
    # SSL and TLS are mutually exclusive
    EMAIL_USE_TLS = False
EMAIL_TIMEOUT = int(os.environ.get('EMAIL_TIMEOUT', '10'))
EMAIL_HOST_USER = os.environ.get('EMAIL_USER', '')
EMAIL_HOST_PASSWORD = os.environ.get('EMAIL_PASS', '')
DEFAULT_FROM_EMAIL = os.environ.get('DEFAULT_FROM_EMAIL') or (
    f"HealthyIO <{EMAIL_HOST_USER}>" if EMAIL_HOST_USER
    else "HealthyIO <noreply@healthyio.local>"
)

# Base URL used in email links and OAuth helpers. Accepts a bare hostname
# (e.g. from Render) and adds the correct scheme automatically.
SITE_BASE_URL = os.environ.get('HEALTHYIO_BASE_URL', '').strip()
if not SITE_BASE_URL:
    SITE_BASE_URL = 'http://localhost:8010' if DEBUG else 'https://healthyio.onrender.com'
elif not SITE_BASE_URL.startswith(('http://', 'https://')):
    SITE_BASE_URL = ('http://' if DEBUG else 'https://') + SITE_BASE_URL

# Reminder engine configuration
REMINDER_INACTIVE_DAYS = int(os.environ.get('REMINDER_INACTIVE_DAYS', '3'))
REMINDER_WEBHOOK_TOKEN = os.environ.get('REMINDER_WEBHOOK_TOKEN', '')

# Allow an explicit backend override (console/filebased/smtp/locmem).
# Otherwise use SMTP only when credentials are configured; otherwise print
# emails to the console so local registration/reminders never hang on Gmail.
EMAIL_BACKEND = os.environ.get('EMAIL_BACKEND') or (
    'django.core.mail.backends.smtp.EmailBackend'
    if EMAIL_HOST_USER and EMAIL_HOST_PASSWORD
    else 'django.core.mail.backends.console.EmailBackend'
)

# --- AUTHENTICATION & ALLAUTH SETTINGS ---
SITE_ID = 1

AUTHENTICATION_BACKENDS = (
    'django.contrib.auth.backends.ModelBackend',
    'allauth.account.auth_backends.AuthenticationBackend',
)

LOGIN_URL = 'login'
LOGIN_REDIRECT_URL = 'dashboard'
LOGOUT_REDIRECT_URL = 'home'

# Allauth specifics to prevent MultipleObjectsReturned and layout bugs
SOCIALACCOUNT_LOGIN_ON_GET = True # Bypasses the intermediate sign-in page
# Use HTTPS in production, HTTP only for local development.
ACCOUNT_DEFAULT_HTTP_PROTOCOL = os.environ.get(
    'ACCOUNT_DEFAULT_HTTP_PROTOCOL',
    'http' if DEBUG else 'https',
)
SOCIALACCOUNT_AUTO_SIGNUP = True # Auto-creates users on Google Auth

# Link a Google login to an existing account with the same (verified) email
# instead of failing with "account already exists".
SOCIALACCOUNT_EMAIL_AUTHENTICATION = True
SOCIALACCOUNT_EMAIL_AUTHENTICATION_AUTO_CONNECT = True

SOCIALACCOUNT_PROVIDERS = {
    'google': {
        'SCOPE': ['profile', 'email'],
        'AUTH_PARAMS': {'access_type': 'online'},
    }
}

# Only register the Google OAuth app when credentials are provided. Without
# credentials the Google button is hidden instead of raising
# SocialApp.DoesNotExist and breaking the login/register pages.
GOOGLE_CLIENT_ID = os.environ.get('GOOGLE_CLIENT_ID', '').strip()
GOOGLE_CLIENT_SECRET = os.environ.get('GOOGLE_CLIENT_SECRET', '').strip()
if GOOGLE_CLIENT_ID and GOOGLE_CLIENT_SECRET:
    SOCIALACCOUNT_PROVIDERS['google']['APP'] = {
        'client_id': GOOGLE_CLIENT_ID,
        'secret': GOOGLE_CLIENT_SECRET,
        'key': '',
    }

# --- PRODUCTION HARDENING ---
# Behind a reverse proxy (Render, etc.) Django needs to know requests are HTTPS
# so allauth builds the correct Google OAuth callback URL.
if not DEBUG:
    SECURE_PROXY_SSL_HEADER = ('HTTP_X_FORWARDED_PROTO', 'https')
    SESSION_COOKIE_SECURE = True
    CSRF_COOKIE_SECURE = True
    SECURE_CONTENT_TYPE_NOSNIFF = True
    SECURE_REFERRER_POLICY = 'same-origin'

    # Render terminates TLS at the edge; leave the redirect off unless you
    # know your health checks follow redirects.
    SECURE_SSL_REDIRECT = os.environ.get(
        'SECURE_SSL_REDIRECT', 'False'
    ).lower() in ('1', 'true', 'yes')
    SECURE_HSTS_SECONDS = int(os.environ.get('SECURE_HSTS_SECONDS', '0'))
    SECURE_HSTS_INCLUDE_SUBDOMAINS = SECURE_HSTS_SECONDS > 0
    SECURE_HSTS_PRELOAD = False

    # Trust the deployed origin for CSRF (admin/login POSTs) on Render and
    # any custom domain configured via HEALTHYIO_BASE_URL.
    for _origin in (SITE_BASE_URL.rstrip('/'), 'https://*.onrender.com'):
        if _origin and _origin not in CSRF_TRUSTED_ORIGINS:
            CSRF_TRUSTED_ORIGINS.append(_origin)

    LOGGING = {
        'version': 1,
        'disable_existing_loggers': False,
        'handlers': {'console': {'class': 'logging.StreamHandler'}},
        'root': {
            'handlers': ['console'],
            'level': os.environ.get('LOG_LEVEL', 'INFO'),
        },
    }