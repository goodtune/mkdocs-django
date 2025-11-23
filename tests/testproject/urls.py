"""URL configuration for test project."""

from django.urls import include, path

urlpatterns = [
    path('docs/', include('mkdocs_django.urls')),
]
