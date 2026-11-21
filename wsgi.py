"""Root WSGI entrypoint for Vercel."""
import os

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'chintamani_web.settings')

from chintamani_web.wsgi import application  # noqa: E402

app = application
