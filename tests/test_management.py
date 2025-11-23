"""Tests for Django management commands."""

from pathlib import Path

import pytest
from django.core.management import call_command
from io import StringIO


@pytest.mark.django_db
def test_build_docs_command():
    """Test the build_docs management command."""
    out = StringIO()
    call_command('build_docs', stdout=out)
    
    output = out.getvalue()
    assert 'Building MkDocs documentation' in output
    assert 'Successfully built documentation' in output


@pytest.mark.django_db
def test_build_docs_command_with_clean():
    """Test the build_docs command with --clean flag."""
    out = StringIO()
    call_command('build_docs', '--clean', stdout=out)
    
    output = out.getvalue()
    assert 'Successfully built documentation' in output
