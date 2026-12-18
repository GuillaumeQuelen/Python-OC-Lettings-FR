"""Project-level views."""
from django.shortcuts import render


def index(request):
    """Display the home page."""
    return render(request, 'index.html')


def trigger_error(request):
    """Raise a ZeroDivisionError to check that Sentry receives errors."""
    return 1 / 0
