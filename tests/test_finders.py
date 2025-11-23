"""Tests for mkdocs_django finders."""

import os
from pathlib import Path

import pytest
from django.conf import settings

from mkdocs_django.finders import MkDocsFinder


@pytest.fixture
def finder():
    """Create a MkDocsFinder instance."""
    # Temporarily override settings for testing
    original_config = getattr(settings, 'MKDOCS_CONFIG_PATH', None)
    settings.MKDOCS_CONFIG_PATH = str(Path(__file__).parent / 'mkdocs.yml')
    
    finder = MkDocsFinder()
    
    yield finder
    
    # Restore original setting
    if original_config is not None:
        settings.MKDOCS_CONFIG_PATH = original_config
    else:
        delattr(settings, 'MKDOCS_CONFIG_PATH')


@pytest.mark.django_db
def test_finder_initialization(finder):
    """Test that the finder initializes correctly."""
    assert finder.prefix == 'docs/'
    assert finder.site_dir is None
    assert finder.storage is None


@pytest.mark.django_db
def test_finder_find_with_prefix(finder):
    """Test finding a file with the correct prefix."""
    # Find index.html
    result = finder.find('docs/index.html')
    
    assert result is not None
    assert os.path.exists(result)
    assert result.endswith('index.html')


@pytest.mark.django_db
def test_finder_find_without_prefix(finder):
    """Test that finding without prefix returns None."""
    result = finder.find('index.html')
    assert result is None


@pytest.mark.django_db
def test_finder_find_all(finder):
    """Test finding with all=True returns a list."""
    result = finder.find('docs/index.html', all=True)
    
    assert isinstance(result, list)
    assert len(result) > 0
    assert os.path.exists(result[0])


@pytest.mark.django_db
def test_finder_list(finder):
    """Test listing all files."""
    files = list(finder.list(ignore_patterns=[]))
    
    assert len(files) > 0
    
    # Check that we have index.html
    paths = [path for path, storage in files]
    assert any('index.html' in path for path in paths)
    
    # All paths should start with the prefix
    assert all(path.startswith('docs/') for path in paths)
