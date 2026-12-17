"""App configuration of the ``profiles`` app."""
from django.apps import AppConfig


class ProfilesConfig(AppConfig):
    """Configuration of the ``profiles`` app."""

    default_auto_field = 'django.db.models.AutoField'
    name = 'profiles'
