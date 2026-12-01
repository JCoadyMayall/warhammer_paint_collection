from django.shortcuts import render, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_POST
from django.conf import settings

import json
from functools import lru_cache
from pathlib import Path

from .models import Paint
from .utils import get_user_collection


PAINTS_FILE_PATHS = Path(settings.BASE_DIR) / "static" / "json"

@lru_cache(maxsize=1)
def load_paints():
    """
    Loops over all JSON files and extracts paint data from them to combine into one list.
    :return: List of paint data.
    """
    paint_data = []
    for file in PAINTS_FILE_PATHS.glob("*.json"):
        with open(file) as paints_file:
            data = json.load(paints_file)

        if isinstance(data, dict):
            data = [data]
        paint_data.extend(data)

    return paint_data


def search_results(request):
    """
    Gets a query from user search.
    Loads all paint data with load_paints() function.
    Creates a list of paint data based on query.
    :param request:
    :return: Search results partial template (returns just search results),
             context dictionary with paint data and number of total paints.
    """
    query = request.GET.get("search", '').lower().strip()

    all_paints = load_paints()
    if query:
        paints = [paint for paint in all_paints if query in paint["name"].lower().strip()]
    else:
        paints = []

    context = {"paints": paints, "count": len(load_paints())}
    return render(request, 'partials/search_results.html', context)


@login_required(login_url="/login/")
@require_POST
def added_paint(request):
    """
    Adds a user selection from search_results to database, with their user_id.
    :param request:
    :return: added_paint partial template (displays added paints),
             context dictionary with paints user has added to their collection.
    """
    # Creates a new database entry with paint data, if entry does not exit, or updates existing one.
    Paint.objects.update_or_create(
        user=request.user,
        paint_id=request.POST.get("id"),
        defaults={
            "name": request.POST.get("name"),
            "brand": request.POST.get("brand"),
            "range": request.POST.get("range"),
            "type": request.POST.get("type"),
            "hex": request.POST.get("hex"),
            "code": request.POST.get("code"),
            "discontinued": request.POST.get("discontinued"),
            "metallic": request.POST.get("metallic"),
        }
    )

    collection = get_user_collection(request.user)
    return render(request, "partials/added_paint.html", {"collection": collection})


def remove_paint(request, pk):
    """
    Removes a user selection from their paint collection, based on its Primary Key (pk).
    :param request:
    :param pk: Primary key of user collection (default is "id"; values are unique).
    :return: Returns the add_paint partial template with the selected paints removed.
    """
    # pk is useful as an argument here as each value will be unique to a single entry
    # By default, pk is auto-assigned id key, as no primary key declared in Paint model
    paint = get_object_or_404(Paint, pk=pk, user=request.user)
    paint.delete()

    collection = get_user_collection(request.user)
    return render(request, "partials/added_paint.html", {"collection": collection})


def home(request):
    return render(request, 'home.html')


@login_required(login_url="/login/")
def paint_collection(request):
    """
    Main app functionality, i.e., displaying collection, adding/removing paints from collection.
    :param request:
    :return: Paint collection page template and user collection database object.
    """
    collection = get_user_collection(request.user)
    return render(request, 'paint_collection.html', context={"collection": collection})