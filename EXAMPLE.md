# Example Django Project with mkdocs-django

This directory contains a simple example Django project demonstrating how to use mkdocs-django.

## Setup

1. Install mkdocs-django:
   ```bash
   pip install mkdocs-django
   ```

2. Configure your Django settings:
   ```python
   # settings.py
   INSTALLED_APPS = [
       # ... other apps
       'django.contrib.staticfiles',
       'mkdocs_django',
   ]
   
   STATICFILES_FINDERS = [
       'django.contrib.staticfiles.finders.FileSystemFinder',
       'django.contrib.staticfiles.finders.AppDirectoriesFinder',
       'mkdocs_django.finders.MkDocsFinder',
   ]
   
   # Optional: customize settings
   MKDOCS_CONFIG_PATH = 'docs/mkdocs.yml'  # default: 'mkdocs.yml'
   MKDOCS_MOUNT_POINT = '/docs/'           # default: '/docs/'
   MKDOCS_STATIC_PREFIX = 'docs/'          # default: 'docs/'
   ```

3. Add URLs:
   ```python
   # urls.py
   from django.urls import include, path
   
   urlpatterns = [
       path('docs/', include('mkdocs_django.urls')),
   ]
   ```

4. Create MkDocs documentation:
   ```yaml
   # mkdocs.yml
   site_name: My Documentation
   nav:
     - Home: index.md
     - User Guide: guide.md
   ```

5. Run development server:
   ```bash
   python manage.py runserver
   ```
   
   Visit http://localhost:8000/docs/ to see your documentation!

6. For production, collect static files:
   ```bash
   python manage.py collectstatic
   ```

## Directory Structure

```
myproject/
├── myproject/
│   ├── settings.py  # Add mkdocs_django to INSTALLED_APPS
│   └── urls.py      # Include mkdocs_django.urls
├── docs/
│   ├── index.md     # Your markdown files
│   └── guide.md
├── mkdocs.yml       # MkDocs configuration
└── manage.py
```
