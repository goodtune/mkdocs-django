"""Django settings for test project."""

import os
from pathlib import Path

# Build paths inside the project
BASE_DIR = Path(__file__).resolve().parent.parent

# SECURITY WARNING: keep the secret key used in production secret!
SECRET_KEY = 'django-insecure-test-key-do-not-use-in-production'

# SECURITY WARNING: don't run with debug turned on in production!
DEBUG = True

ALLOWED_HOSTS = []

# Application definition
INSTALLED_APPS = [
    'django.contrib.staticfiles',
    'mkdocs_django',
]

MIDDLEWARE = []

ROOT_URLCONF = 'testproject.urls'

TEMPLATES = []

WSGI_APPLICATION = 'testproject.wsgi.application'

# Database
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': ':memory:',
    }
}

# Static files (CSS, JavaScript, Images)
STATIC_URL = '/static/'
STATIC_ROOT = BASE_DIR / 'staticfiles'

STATICFILES_FINDERS = [
    'django.contrib.staticfiles.finders.FileSystemFinder',
    'django.contrib.staticfiles.finders.AppDirectoriesFinder',
    'mkdocs_django.finders.MkDocsFinder',
]

# MkDocs Django settings
MKDOCS_CONFIG_PATH = str(BASE_DIR / 'mkdocs.yml')
MKDOCS_MOUNT_POINT = '/docs/'
MKDOCS_STATIC_PREFIX = 'docs/'

DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'
