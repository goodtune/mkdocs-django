"""Configuration settings for mkdocs_django."""

from django.conf import settings


def get_mkdocs_config_path():
    """Get the path to the mkdocs.yml configuration file."""
    return getattr(settings, 'MKDOCS_CONFIG_PATH', 'mkdocs.yml')


def get_mkdocs_mount_point():
    """Get the URL mount point for the documentation."""
    return getattr(settings, 'MKDOCS_MOUNT_POINT', '/docs/')


def get_mkdocs_static_prefix():
    """Get the static files prefix for documentation files."""
    return getattr(settings, 'MKDOCS_STATIC_PREFIX', 'docs/')
