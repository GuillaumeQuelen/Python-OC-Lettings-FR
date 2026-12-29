"""Tests of the ``profiles`` app."""
import pytest
from django.contrib.auth.models import User
from django.urls import reverse
from pytest_django.asserts import assertTemplateUsed

from .models import Profile


@pytest.fixture
def profile_obj(db):
    """Create one user and its profile in the test database."""
    user = User.objects.create_user(username='alice', password='secret')
    return Profile.objects.create(user=user, favorite_city='Paris')


def test_profile_str(profile_obj):
    """A profile is displayed as its username."""
    assert str(profile_obj) == 'alice'


def test_index_url():
    """The profiles list is served at /profiles/."""
    assert reverse('profiles:index') == '/profiles/'


def test_profile_url():
    """A profile detail is served at /profiles/<username>/."""
    assert reverse('profiles:profile', kwargs={'username': 'alice'}) == '/profiles/alice/'


def test_index_view(client, profile_obj):
    """The profiles list shows the existing profiles."""
    response = client.get(reverse('profiles:index'))
    assert response.status_code == 200
    assertTemplateUsed(response, 'profiles/index.html')
    assert 'alice' in response.content.decode()


def test_profile_view(client, profile_obj):
    """The detail page shows the requested profile."""
    url = reverse('profiles:profile', kwargs={'username': 'alice'})
    response = client.get(url)
    assert response.status_code == 200
    assertTemplateUsed(response, 'profiles/profile.html')
    content = response.content.decode()
    assert 'alice' in content
    assert 'Paris' in content


def test_profile_view_unknown_user_returns_404(client, db):
    """An unknown username returns the custom 404 page."""
    response = client.get(reverse('profiles:profile', kwargs={'username': 'inconnu'}))
    assert response.status_code == 404
    assertTemplateUsed(response, '404.html')


def test_index_view_uses_two_queries(client, profile_obj, django_assert_num_queries):
    """One query counts the profiles, one loads them with their users."""
    bob = User.objects.create_user(username='bob', password='secret')
    Profile.objects.create(user=bob)
    with django_assert_num_queries(2):
        client.get(reverse('profiles:index'))


def test_index_view_is_paginated(client, db):
    """The eleventh profile is on the second page only."""
    for number in range(1, 12):
        user = User.objects.create_user(username=f'user{number}', password='secret')
        Profile.objects.create(user=user)
    url = reverse('profiles:index')
    first_page = client.get(url).content.decode()
    second_page = client.get(url, {'page': 2}).content.decode()
    assert 'user10<' in first_page
    assert 'user11<' not in first_page
    assert 'user10<' not in second_page
    assert 'user11<' in second_page
