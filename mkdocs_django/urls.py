"""URL configuration for MkDocs Django."""

from django.urls import re_path

from .views import serve_docs

app_name = "mkdocs_django"

urlpatterns = [
    # Match any path including empty path for index
    re_path(r"^(?P<path>.*)$", serve_docs, name="docs"),
]
