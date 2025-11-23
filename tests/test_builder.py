"""Tests for mkdocs_django builder."""

import os
import tempfile
from pathlib import Path

import pytest

from mkdocs_django.builder import MkDocsBuilder


@pytest.fixture
def test_config_path():
    """Provide the path to the test mkdocs.yml file."""
    return str(Path(__file__).parent / 'mkdocs.yml')


def test_builder_initialization(test_config_path):
    """Test that the builder initializes correctly."""
    builder = MkDocsBuilder(config_path=test_config_path)
    assert builder.config_path == test_config_path
    assert builder._site_dir is None


def test_builder_get_config(test_config_path):
    """Test that the builder can load the configuration."""
    builder = MkDocsBuilder(config_path=test_config_path)
    config = builder.get_config()
    
    assert config is not None
    assert config['site_name'] == 'Test Documentation'


def test_builder_build(test_config_path):
    """Test that the builder can build documentation."""
    builder = MkDocsBuilder(config_path=test_config_path)
    site_dir = builder.build()
    
    assert site_dir is not None
    assert os.path.exists(site_dir)
    
    # Check that index.html was generated
    index_path = os.path.join(site_dir, 'index.html')
    assert os.path.exists(index_path)
    
    # Check that about page was generated
    about_path = os.path.join(site_dir, 'about', 'index.html')
    assert os.path.exists(about_path)


def test_builder_get_site_dir(test_config_path):
    """Test that get_site_dir returns the correct directory."""
    builder = MkDocsBuilder(config_path=test_config_path)
    
    # Before build, should be None
    assert builder.get_site_dir() is None
    
    # After build, should return the directory
    site_dir = builder.build()
    assert builder.get_site_dir() == site_dir
