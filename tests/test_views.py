"""Tests for mkdocs_django views."""

from pathlib import Path

import pytest
from django.conf import settings
from django.test import RequestFactory
from django.http import Http404

from mkdocs_django.views import DocumentationView, serve_docs


@pytest.fixture
def request_factory():
    """Provide a RequestFactory instance."""
    return RequestFactory()


@pytest.fixture
def setup_test_config():
    """Setup test configuration."""
    original_config = getattr(settings, 'MKDOCS_CONFIG_PATH', None)
    settings.MKDOCS_CONFIG_PATH = str(Path(__file__).parent / 'mkdocs.yml')
    
    yield
    
    if original_config is not None:
        settings.MKDOCS_CONFIG_PATH = original_config
    else:
        delattr(settings, 'MKDOCS_CONFIG_PATH')


@pytest.mark.django_db
def test_documentation_view_get_index(request_factory, setup_test_config):
    """Test serving the index page."""
    request = request_factory.get('/docs/')
    view = DocumentationView()
    
    response = view.get(request, path='')
    
    assert response.status_code == 200
    assert b'Welcome to Test Documentation' in response.content
    assert response['Content-Type'].startswith('text/html')


@pytest.mark.django_db
def test_documentation_view_get_about(request_factory, setup_test_config):
    """Test serving the about page."""
    request = request_factory.get('/docs/about/')
    view = DocumentationView()
    
    response = view.get(request, path='about/')
    
    assert response.status_code == 200
    assert b'About' in response.content


@pytest.mark.django_db
def test_documentation_view_404(request_factory, setup_test_config):
    """Test that non-existent pages raise 404."""
    request = request_factory.get('/docs/nonexistent/')
    view = DocumentationView()
    
    with pytest.raises(Http404):
        view.get(request, path='nonexistent/')


@pytest.mark.django_db
def test_documentation_view_security(request_factory, setup_test_config):
    """Test that path traversal attacks are prevented."""
    request = request_factory.get('/docs/../etc/passwd')
    view = DocumentationView()
    
    with pytest.raises(Http404):
        view.get(request, path='../etc/passwd')


@pytest.mark.django_db
def test_serve_docs_function(request_factory, setup_test_config):
    """Test the serve_docs function wrapper."""
    request = request_factory.get('/docs/')
    
    response = serve_docs(request, path='')
    
    assert response.status_code == 200
    assert b'Welcome to Test Documentation' in response.content
