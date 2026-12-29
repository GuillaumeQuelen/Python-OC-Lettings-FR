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
    """An address is displayed as its number and street."""
    assert str(letting_obj.address) == '7217 Bedford Street'


def test_letting_str(letting_obj):
    """A letting is displayed as its title."""
    assert str(letting_obj) == 'Joshua Tree Green Haus'


def test_index_url():
    """The lettings list is served at /lettings/."""
    assert reverse('lettings:index') == '/lettings/'


def test_letting_url():
    """A letting detail is served at /lettings/<id>/."""
    assert reverse('lettings:letting', kwargs={'letting_id': 1}) == '/lettings/1/'


def test_index_view(client, letting_obj):
    """The lettings list shows the existing lettings."""
    response = client.get(reverse('lettings:index'))
    assert response.status_code == 200
    assertTemplateUsed(response, 'lettings/index.html')
    assert 'Joshua Tree Green Haus' in response.content.decode()


def test_letting_view(client, letting_obj):
    """The detail page shows the requested letting."""
    url = reverse('lettings:letting', kwargs={'letting_id': letting_obj.id})
    response = client.get(url)
    assert response.status_code == 200
    assertTemplateUsed(response, 'lettings/letting.html')
    assert 'Joshua Tree Green Haus' in response.content.decode()


def test_letting_view_unknown_id_returns_404(client, db):
    """An unknown letting id returns the custom 404 page."""
    response = client.get(reverse('lettings:letting', kwargs={'letting_id': 999}))
    assert response.status_code == 404
    assertTemplateUsed(response, '404.html')


def test_index_view_is_paginated(client, db):
    """The eleventh letting is on the second page only."""
    for number in range(1, 12):
        address = Address.objects.create(
            number=number, street='Main Street', city='Albany',
            state='NY', zip_code=12207, country_iso_code='USA',
        )
        Letting.objects.create(title=f'Letting n{number}.', address=address)
    url = reverse('lettings:index')
    first_page = client.get(url).content.decode()
    second_page = client.get(url, {'page': 2}).content.decode()
    assert 'Letting n10.' in first_page
    assert 'Letting n11.' not in first_page
    assert 'Letting n10.' not in second_page
    assert 'Letting n11.' in second_page
