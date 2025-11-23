"""Views for serving MkDocs documentation."""

import mimetypes
import os

from django.http import Http404, HttpResponse
from django.views.generic import View
from django.utils.decorators import method_decorator
from django.views.decorators.cache import cache_page

from .builder import MkDocsBuilder


class DocumentationView(View):
    """
    Serve MkDocs generated documentation.
    
    This view serves static HTML and assets from the MkDocs build output.
    """
    
    # Cache documentation for 5 minutes in development, longer in production
    cache_timeout = 300
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.builder = MkDocsBuilder()
    
    @method_decorator(cache_page(cache_timeout))
    def get(self, request, path=''):
        """
        Serve a documentation file.
        
        Args:
            request: The HTTP request
            path: The relative path to the documentation file
        
        Returns:
            HttpResponse with the file content
        """
        # Build the documentation if not already built
        site_dir = self.builder.build(clean=False)
        
        # Default to index.html for directory requests
        if not path or path.endswith('/'):
            path = os.path.join(path, 'index.html')
        
        # Construct the full file path
        file_path = os.path.join(site_dir, path)
        
        # Security check: ensure the file is within site_dir
        file_path = os.path.abspath(file_path)
        site_dir = os.path.abspath(site_dir)
        
        if not file_path.startswith(site_dir):
            raise Http404("Invalid path")
        
        # Check if file exists
        if not os.path.exists(file_path) or not os.path.isfile(file_path):
            raise Http404("Documentation page not found")
        
        # Read and serve the file
        try:
            with open(file_path, 'rb') as f:
                content = f.read()
            
            # Determine content type
            content_type, _ = mimetypes.guess_type(file_path)
            if content_type is None:
                content_type = 'application/octet-stream'
            
            return HttpResponse(content, content_type=content_type)
        
        except IOError:
            raise Http404("Error reading file")


# Convenience function for use in URLconf
def serve_docs(request, path=''):
    """
    Functional view wrapper for DocumentationView.
    
    Args:
        request: The HTTP request
        path: The relative path to the documentation file
    
    Returns:
        HttpResponse with the documentation content
    """
    view = DocumentationView.as_view()
    return view(request, path=path)
