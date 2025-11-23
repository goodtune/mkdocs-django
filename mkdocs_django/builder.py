"""MkDocs builder integration."""

import os
import tempfile
from pathlib import Path

from mkdocs.config import load_config
from mkdocs.commands.build import build

from .conf import get_mkdocs_config_path


class MkDocsBuilder:
    """
    Handles building MkDocs documentation.
    
    This class uses MkDocs' internal Python API to build documentation
    from a mkdocs.yml configuration file.
    """
    
    def __init__(self, config_path=None):
        """
        Initialize the builder.
        
        Args:
            config_path: Path to mkdocs.yml file (defaults to settings value)
        """
        self.config_path = config_path or get_mkdocs_config_path()
        self._site_dir = None
    
    def get_config(self):
        """
        Load and return the MkDocs configuration.
        
        Returns:
            MkDocs configuration object
        """
        return load_config(self.config_path)
    
    def build(self, clean=True):
        """
        Build the MkDocs documentation.
        
        Args:
            clean: Whether to clean the site directory before building
        
        Returns:
            Path to the site directory containing built documentation
        """
        config = self.get_config()
        
        # If site_dir is not specified in config, use a temp directory
        if not config.get('site_dir'):
            if self._site_dir is None:
                self._site_dir = tempfile.mkdtemp(prefix='mkdocs_django_')
            config['site_dir'] = self._site_dir
        else:
            self._site_dir = config['site_dir']
        
        # Build the documentation
        build(config, dirty=not clean)
        
        return self._site_dir
    
    def get_site_dir(self):
        """
        Get the site directory path.
        
        Returns:
            Path to the site directory, or None if not yet built
        """
        return self._site_dir
