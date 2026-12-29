"""Tests of the project-level views."""
from django.urls import reverse
from pytest_django.asserts import assertTemplateUsed


def test_index_url():
    """The home page is served at /."""
    assert reverse('index') == '/'


def test_index_view(client):
    """The home page renders the index template."""
    response = client.get(reverse('index'))
    assert response.status_code == 200
    assertTemplateUsed(response, 'index.html')


def test_trigger_error_returns_500_page(admin_client):
    """The Sentry test view fails with the custom 500 page."""
    admin_client.raise_request_exception = False
    response = admin_client.get(reverse('sentry-debug'))
    assert response.status_code == 500
    assertTemplateUsed(response, '500.html')


def test_trigger_error_is_reserved_to_staff(client, db):
    """An anonymous visitor is sent to the admin login page."""
    response = client.get(reverse('sentry-debug'))
    assert response.status_code == 302
    assert '/admin/login/' in response.url
