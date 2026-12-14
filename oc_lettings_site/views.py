"""Project-level views (profile views will move to the profiles app)."""
from django.shortcuts import render

from .models import Profile


def index(request):
    """Display the home page."""
    return render(request, 'index.html')


def profiles_index(request):
    """Display the list of all profiles."""
    profiles_list = Profile.objects.all()
    context = {'profiles_list': profiles_list}
    return render(request, 'profiles_index.html', context)


def profile(request, username):
    """Display the details of one profile."""
    profile = Profile.objects.get(user__username=username)
    context = {'profile': profile}
    return render(request, 'profile.html', context)
