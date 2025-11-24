"""Pytest configuration for mkdocs_django tests."""

import os
import sys
from pathlib import Path

# Add the parent directory to the path so we can import mkdocs_django
sys.path.insert(0, str(Path(__file__).parent.parent))

# Add tests directory to path so we can import testproject
sys.path.insert(0, str(Path(__file__).parent))

# Set Django settings module for tests
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "testproject.settings")


def pytest_configure(config):
    """Configure pytest with Django settings."""
    import django

    django.setup()
