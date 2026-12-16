"""Tests of the ``lettings`` app."""
import pytest
from django.urls import reverse
from pytest_django.asserts import assertTemplateUsed

from .models import Address, Letting


@pytest.fixture
def letting_obj(db):
    """Create one address and one letting in the test database."""
    address = Address.objects.create(
        number=7217, street='Bedford Street', city='Brunswick',
        state='GA', zip_code=31525, country_iso_code='USA',
    )
    return Letting.objects.create(title='Joshua Tree Green Haus', address=address)


def test_address_str(letting_obj):
    assert str(letting_obj.address) == '7217 Bedford Street'


def test_letting_str(letting_obj):
    assert str(letting_obj) == 'Joshua Tree Green Haus'


def test_index_url():
    assert reverse('lettings:index') == '/lettings/'


def test_letting_url():
    assert reverse('lettings:letting', kwargs={'letting_id': 1}) == '/lettings/1/'


def test_index_view(client, letting_obj):
    response = client.get(reverse('lettings:index'))
    assert response.status_code == 200
    assertTemplateUsed(response, 'lettings/index.html')
    assert 'Joshua Tree Green Haus' in response.content.decode()


def test_letting_view(client, letting_obj):
    url = reverse('lettings:letting', kwargs={'letting_id': letting_obj.id})
    response = client.get(url)
    assert response.status_code == 200
    assertTemplateUsed(response, 'lettings/letting.html')
    assert 'Joshua Tree Green Haus' in response.content.decode()


def test_letting_view_unknown_id_returns_404(client, db):
    response = client.get(reverse('lettings:letting', kwargs={'letting_id': 999}))
    assert response.status_code == 404
    assertTemplateUsed(response, '404.html')
