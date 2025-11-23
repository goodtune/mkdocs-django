"""Tests for mkdocs_django configuration."""

import pytest
from django.conf import settings
from django.test import override_settings

from mkdocs_django.conf import (
    get_mkdocs_config_path,
    get_mkdocs_mount_point,
    get_mkdocs_static_prefix
)


def test_get_mkdocs_config_path_default():
    """Test default mkdocs config path."""
    with override_settings():
        if hasattr(settings, 'MKDOCS_CONFIG_PATH'):
            delattr(settings, 'MKDOCS_CONFIG_PATH')
        result = get_mkdocs_config_path()
        assert result == 'mkdocs.yml'


def test_get_mkdocs_config_path_custom():
    """Test custom mkdocs config path."""
    with override_settings(MKDOCS_CONFIG_PATH='/custom/path/mkdocs.yml'):
        result = get_mkdocs_config_path()
        assert result == '/custom/path/mkdocs.yml'


def test_get_mkdocs_mount_point_default():
    """Test default mount point."""
    with override_settings():
        if hasattr(settings, 'MKDOCS_MOUNT_POINT'):
            delattr(settings, 'MKDOCS_MOUNT_POINT')
        result = get_mkdocs_mount_point()
        assert result == '/docs/'


def test_get_mkdocs_mount_point_custom():
    """Test custom mount point."""
    with override_settings(MKDOCS_MOUNT_POINT='/documentation/'):
        result = get_mkdocs_mount_point()
        assert result == '/documentation/'


def test_get_mkdocs_static_prefix_default():
    """Test default static prefix."""
    with override_settings():
        if hasattr(settings, 'MKDOCS_STATIC_PREFIX'):
            delattr(settings, 'MKDOCS_STATIC_PREFIX')
        result = get_mkdocs_static_prefix()
        assert result == 'docs/'


def test_get_mkdocs_static_prefix_custom():
    """Test custom static prefix."""
    with override_settings(MKDOCS_STATIC_PREFIX='documentation/'):
        result = get_mkdocs_static_prefix()
        assert result == 'documentation/'
