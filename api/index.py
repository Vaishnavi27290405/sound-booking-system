"""Vercel serverless entrypoint exposing the Django WSGI application."""
import os
import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'chintamani_web.settings')

from chintamani_web.wsgi import application  # noqa: E402

app = application
