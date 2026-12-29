"""Project-level views."""
from django.shortcuts import render
from django.contrib.admin.views.decorators import staff_member_required


def index(request):
    """Display the home page."""
    return render(request, 'index.html')


@staff_member_required
def trigger_error(request):
    """Raise a ZeroDivisionError to check that Sentry receives errors."""
    return 1 / 0
