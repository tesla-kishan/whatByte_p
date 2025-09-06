"""
Development settings for healthcare_backend project.
Uses SQLite for easier development setup.
"""

from .settings import *
from decouple import config

# Override database to use SQLite for development
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}

# Development-specific settings
DEBUG = True
ALLOWED_HOSTS = ['localhost', '127.0.0.1']

# Disable CORS for development
CORS_ALLOW_ALL_ORIGINS = True
