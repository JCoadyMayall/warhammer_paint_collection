from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.conf import settings

import json
from functools import lru_cache
from pathlib import Path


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

    request.session["user_paints"] = paints
    print(request.session["user_paints"])
    context = {"paints": paints, "count": len(load_paints())}
    return render(request, 'partials/search_results.html', context)


def added_paint(request):
    # Need to add a .save() in here somewhere to add paints to database(?)
    user_paints = request.session['user_paints']
    context = {"user_paints": user_paints}
    return render(request, 'partials/added_paint.html', context)


def home(request):
    return render(request, 'home.html')


@login_required(login_url="/login/")
# Only displays if a user is logged in.
def paint_collection(request):
    """
    Main app functionality, i.e., adding paints to collection, viewing collection.
    :param request:
    :return: Paint collection page template.
    """
    return render(request, 'paint_collection.html')