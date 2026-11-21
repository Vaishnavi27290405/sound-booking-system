"""
WSGI config for chintamani_web project.
Exposes the WSGI callable as `application` and `app` for Vercel deployment.
"""

import os
from django.core.wsgi import get_wsgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'chintamani_web.settings')

application = get_wsgi_application()
app = application
