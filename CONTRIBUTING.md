# Contributing to mkdocs-django

Thank you for considering contributing to mkdocs-django!

## Development Setup

This project uses [uv](https://github.com/astral-sh/uv) for fast, reliable Python package management.

1. Install uv (if not already installed):
   ```bash
   curl -LsSf https://astral.sh/uv/install.sh | sh
   # or on macOS/Linux with Homebrew:
   # brew install uv
   # or on Windows:
   # powershell -c "irm https://astral.sh/uv/install.ps1 | iex"
   ```

2. Clone the repository:
   ```bash
   git clone https://github.com/goodtune/mkdocs-django.git
   cd mkdocs-django
   ```

3. Install dependencies:
   ```bash
   uv sync --all-extras
   ```

4. Run tests:
   ```bash
   uv run pytest tests/ -v
   ```

## Running Tests

The test suite uses pytest and covers multiple Python and Django versions:

```bash
# Run all tests
uv run pytest tests/

# Run with coverage
uv run pytest tests/ --cov=mkdocs_django --cov-report=term-missing

# Run specific test file
uv run pytest tests/test_builder.py -v
```

## Code Quality

We use ruff for linting and formatting:

```bash
# Check code
uv run ruff check mkdocs_django/ tests/

# Format code
uv run ruff format mkdocs_django/ tests/

# Fix auto-fixable issues
uv run ruff check --fix mkdocs_django/ tests/
```

## Continuous Integration

We use GitHub Actions for CI/CD:

- **Test Workflow**: Runs on every pull request and push to main
  - Tests against Python 3.11, 3.12, 3.13
  - Tests against Django 4.2, 5.2
  - Runs ruff linting checks

- **Publish Workflow**: Runs on release creation
  - Builds the package
  - Publishes to PyPI using trusted publishing
  - Optional TestPyPI publishing via workflow dispatch

## Pull Request Process

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Make your changes
4. Add tests for your changes
5. Ensure all tests pass and code is formatted
6. Commit your changes (`git commit -m 'Add amazing feature'`)
7. Push to your fork (`git push origin feature/amazing-feature`)
8. Open a Pull Request

## Testing Matrix

The CI runs tests across:
- Python: 3.11, 3.12, 3.13
- Django: 4.2, 5.2

Note: Python 3.13 is excluded from Django 4.2 tests as Django 4.2 doesn't officially support Python 3.13.

## Release Process

1. Update version in `pyproject.toml`
2. Update CHANGELOG.md
3. Create a git tag: `git tag v0.1.0`
4. Push the tag: `git push origin v0.1.0`
5. Create a GitHub release
6. The publish workflow will automatically publish to PyPI

## Questions?

Feel free to open an issue for any questions or concerns.
