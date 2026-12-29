"""Views of the ``lettings`` app."""
import logging

from django.core.paginator import Paginator
from django.http import Http404
from django.shortcuts import render

from .models import Letting

logger = logging.getLogger(__name__)

LETTINGS_PER_PAGE = 10


def index(request):
    """Display the list of all lettings."""
    paginator = Paginator(Letting.objects.order_by('id'), LETTINGS_PER_PAGE)
    lettings_list = paginator.get_page(request.GET.get('page'))
    logger.info('Lettings list requested')
    context = {'lettings_list': lettings_list}
    return render(request, 'lettings/index.html', context)


def letting(request, letting_id):
    """Display the title and address of one letting."""
    try:
        letting = Letting.objects.get(id=letting_id)
    except Letting.DoesNotExist:
        logger.warning('Letting %s not found', letting_id)
        raise Http404('Letting not found')
    logger.info('Letting %s requested', letting_id)
    context = {
        'title': letting.title,
        'address': letting.address,
    }
    return render(request, 'lettings/letting.html', context)
