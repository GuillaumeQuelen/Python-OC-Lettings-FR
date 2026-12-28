"""Views of the ``profiles`` app."""
import logging

from django.http import Http404
from django.shortcuts import render

from .models import Profile

logger = logging.getLogger(__name__)


def index(request):
    """Display the list of all profiles."""
    profiles_list = Profile.objects.select_related('user')
    logger.info('Profiles list requested')
    context = {'profiles_list': profiles_list}
    return render(request, 'profiles/index.html', context)


def profile(request, username):
    """Display the details of one profile."""
    try:
        profile = Profile.objects.get(user__username=username)
    except Profile.DoesNotExist:
        logger.warning('Profile %s not found', username)
        raise Http404('Profile not found')
    logger.info('Profile %s requested', username)
    context = {'profile': profile}
    return render(request, 'profiles/profile.html', context)
