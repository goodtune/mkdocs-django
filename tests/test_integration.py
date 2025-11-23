"""Integration tests for mkdocs_django with Django's collectstatic."""

import os
from pathlib import Path

import pytest
from django.conf import settings
from django.core.management import call_command


@pytest.fixture
def clean_staticfiles():
    """Clean staticfiles directory before and after tests."""
    staticfiles_dir = Path(settings.STATIC_ROOT)
    
    # Clean before
    if staticfiles_dir.exists():
        import shutil
        shutil.rmtree(staticfiles_dir)
    
    yield
    
    # Clean after
    if staticfiles_dir.exists():
        import shutil
        shutil.rmtree(staticfiles_dir)


@pytest.mark.django_db
def test_collectstatic_integration(clean_staticfiles):
    """Test that collectstatic collects MkDocs files."""
    # Run collectstatic
    call_command('collectstatic', '--noinput', verbosity=0)
    
    # Check that files were collected
    staticfiles_dir = Path(settings.STATIC_ROOT)
    assert staticfiles_dir.exists()
    
    # Check for index.html
    index_path = staticfiles_dir / 'docs' / 'index.html'
    assert index_path.exists()
    
    # Check content
    content = index_path.read_text()
    assert 'Welcome to Test Documentation' in content


@pytest.mark.django_db
def test_collectstatic_includes_images(clean_staticfiles):
    """Test that images are included in collectstatic."""
    call_command('collectstatic', '--noinput', verbosity=0)
    
    staticfiles_dir = Path(settings.STATIC_ROOT)
    
    # Check for image file
    img_path = staticfiles_dir / 'docs' / 'img' / 'example.png'
    assert img_path.exists()
    
    # Verify it's a valid file
    assert img_path.stat().st_size > 0


@pytest.mark.django_db
def test_collectstatic_includes_css_and_js(clean_staticfiles):
    """Test that CSS and JS files are collected."""
    call_command('collectstatic', '--noinput', verbosity=0)
    
    staticfiles_dir = Path(settings.STATIC_ROOT)
    
    # Check for CSS
    css_path = staticfiles_dir / 'docs' / 'css' / 'theme.css'
    assert css_path.exists()
    
    # Check for JS
    js_path = staticfiles_dir / 'docs' / 'js' / 'theme.js'
    assert js_path.exists()


@pytest.mark.django_db
def test_collectstatic_no_double_prefix(clean_staticfiles):
    """Test that files don't have a double 'docs' prefix."""
    call_command('collectstatic', '--noinput', verbosity=0)
    
    staticfiles_dir = Path(settings.STATIC_ROOT)
    
    # Should be docs/index.html, not docs/docs/index.html
    correct_path = staticfiles_dir / 'docs' / 'index.html'
    wrong_path = staticfiles_dir / 'docs' / 'docs' / 'index.html'
    
    assert correct_path.exists()
    assert not wrong_path.exists()
