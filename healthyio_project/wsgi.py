"""
WSGI config for healthyio_project project.

It exposes the WSGI callable as a module-level variable named ``application``.

For more information on this file, see
https://docs.djangoproject.com/en/5.0/howto/deployment/wsgi/
"""

import os
import sys

from django.core.wsgi import get_wsgi_application

# Ensure the project root is in the Python path so 'core' app is discoverable
PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)
# Also add apps directory explicitly
APPS_DIR = os.path.join(PROJECT_ROOT, 'core')
if APPS_DIR not in sys.path:
    sys.path.insert(0, APPS_DIR)  # force render rebuild

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'healthyio_project.settings')

application = get_wsgi_application()
