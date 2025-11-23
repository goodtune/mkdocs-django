"""Django app configuration for mkdocs_django."""

from django.apps import AppConfig


class MkDocsDjangoConfig(AppConfig):
    """Configuration for the MkDocs Django application."""
    
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'mkdocs_django'
    verbose_name = 'MkDocs Django'
