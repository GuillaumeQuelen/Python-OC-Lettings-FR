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
