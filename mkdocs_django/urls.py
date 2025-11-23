"""URL configuration for MkDocs Django."""

from django.urls import path, re_path

from .views import serve_docs
from .conf import get_mkdocs_mount_point


app_name = 'mkdocs_django'

urlpatterns = [
    # Match any path including empty path for index
    re_path(r'^(?P<path>.*)$', serve_docs, name='docs'),
]
