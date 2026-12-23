"""
Django settings for chintamani_web project.
Configured for Local Development and Cloud / Vercel Deployment.
"""

from pathlib import Path
import contextlib
import hashlib
import os
import secrets
import shutil
import sqlite3
import dj_database_url

BASE_DIR = Path(__file__).resolve().parent.parent

ON_VERCEL = bool(os.environ.get('VERCEL'))

SECRET_KEY = os.environ.get('SECRET_KEY')
if not SECRET_KEY:
    if not ON_VERCEL:
        SECRET_KEY = 'django-insecure-local-development-only'
    elif os.environ.get('DATABASE_URL'):
        # Must be identical on every serverless instance so stored sessions stay valid.
        SECRET_KEY = hashlib.sha256(f"django:{os.environ['DATABASE_URL']}".encode()).hexdigest()
    else:
        SECRET_KEY = secrets.token_urlsafe(50)

DEBUG = os.environ.get('DJANGO_DEBUG', 'False' if ON_VERCEL else 'True') == 'True'

ALLOWED_HOSTS = ['*']

CSRF_TRUSTED_ORIGINS = [
    'https://*.vercel.app',
    'http://localhost:8000',
    'http://127.0.0.1:8000',
]

INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'whitenoise.runserver_nostatic',
    'django.contrib.staticfiles',
    'sound_app',
]

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'whitenoise.middleware.WhiteNoiseMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = 'chintamani_web.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [BASE_DIR / 'templates'],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.debug',
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
                'sound_app.context_processors.global_sound_info',
            ],
        },
    },
]

WSGI_APPLICATION = 'chintamani_web.wsgi.application'

# Database Configuration (Supports SQLite locally and PostgreSQL on Cloud/Vercel)
SQLITE_PATH = BASE_DIR / 'db.sqlite3'
if ON_VERCEL and not os.environ.get('DATABASE_URL'):
    # Vercel's filesystem is read-only except /tmp, so work on a writable copy of the bundled database.
    tmp_db = Path('/tmp/db.sqlite3')
    if not tmp_db.exists() and SQLITE_PATH.exists():
        shutil.copy(SQLITE_PATH, tmp_db)
        # The demo account passwords are published in the README, so they must not work online.
        with contextlib.closing(sqlite3.connect(tmp_db)) as connection, connection:
            connection.execute("UPDATE auth_user SET password = '!' WHERE username IN ('admin', 'client')")
    SQLITE_PATH = tmp_db

DATABASES = {
    'default': dj_database_url.config(
        default=f"sqlite:///{SQLITE_PATH}",
        conn_max_age=600
    )
}

AUTH_PASSWORD_VALIDATORS = [
    {
        'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator',
        'OPTIONS': {
            'min_length': 4,
        }
    },
]

LANGUAGE_CODE = 'en-us'
TIME_ZONE = 'Asia/Kolkata'
USE_I18N = True
USE_TZ = True

STATIC_URL = '/static/'
STATICFILES_DIRS = [BASE_DIR / 'static']
STATIC_ROOT = BASE_DIR / 'staticfiles'
WHITENOISE_USE_FINDERS = True

STORAGES = {
    "default": {
        "BACKEND": "django.core.files.storage.FileSystemStorage",
    },
    "staticfiles": {
        "BACKEND": "whitenoise.storage.CompressedStaticFilesStorage",
    },
}

MEDIA_URL = '/media/'
MEDIA_ROOT = BASE_DIR / 'media'

LOGIN_URL = 'login'
LOGIN_REDIRECT_URL = 'my_bookings'
LOGOUT_REDIRECT_URL = 'home'

DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'
