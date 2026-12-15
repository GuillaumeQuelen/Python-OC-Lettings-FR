"""Views of the ``lettings`` app."""
from django.shortcuts import get_object_or_404, render

from .models import Letting


def index(request):
    """Display the list of all lettings."""
    lettings_list = Letting.objects.all()
    context = {'lettings_list': lettings_list}
    return render(request, 'lettings/index.html', context)


def letting(request, letting_id):
    """Display the title and address of one letting."""
    letting = get_object_or_404(Letting, id=letting_id)
    context = {
        'title': letting.title,
        'address': letting.address,
    }
    return render(request, 'lettings/letting.html', context)
