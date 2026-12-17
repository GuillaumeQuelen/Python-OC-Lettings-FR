"""Views of the ``profiles`` app."""
from django.shortcuts import get_object_or_404, render

from .models import Profile


def index(request):
    """Display the list of all profiles."""
    profiles_list = Profile.objects.all()
    context = {'profiles_list': profiles_list}
    return render(request, 'profiles/index.html', context)


def profile(request, username):
    """Display the details of one profile."""
    profile = get_object_or_404(Profile, user__username=username)
    context = {'profile': profile}
    return render(request, 'profiles/profile.html', context)
