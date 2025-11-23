"""Management command to build MkDocs documentation."""

from django.core.management.base import BaseCommand

from mkdocs_django.builder import MkDocsBuilder


class Command(BaseCommand):
    """Build MkDocs documentation."""
    
    help = 'Build MkDocs documentation'
    
    def add_arguments(self, parser):
        """Add command arguments."""
        parser.add_argument(
            '--clean',
            action='store_true',
            help='Clean the site directory before building',
        )
    
    def handle(self, *args, **options):
        """Handle the command."""
        clean = options.get('clean', False)
        
        self.stdout.write('Building MkDocs documentation...')
        
        builder = MkDocsBuilder()
        site_dir = builder.build(clean=clean)
        
        self.stdout.write(
            self.style.SUCCESS(f'Successfully built documentation to: {site_dir}')
        )
