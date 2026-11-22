from django.shortcuts import render, redirect
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.conf import settings

import json
from functools import lru_cache
from pathlib import Path



PAINTS_FILE_PATHS = Path(settings.BASE_DIR) / "static" / "json"


def load_paints():
    filenames = []
    for file in PAINTS_FILE_PATHS.glob("*.json"):
        with open(file) as paints_file:
            data = json.load(paints_file)

        if isinstance(data, dict):
            data = [data]

        for item in data:
            item["source"] = file.stem
        filenames.extend(data)

    return filenames


def search_paints(request):
    context = {'count': len(load_paints())}
    return render(request, 'paint_collection.html', context)


def search_results(request):
    query = request.GET.get("search", '')

    all_paints = load_paints()
    if query:
        paints = [paint for paint in all_paints if query in paint["name"]]
    else:
        paints = []

    context = {"paints": paints, "count": len(load_paints())}
    return render(request, 'search_results.html', context)


def home(request):
    return render(request, 'home.html')


def login_user(request):
    """
    Checks if form is being submitted - if so, validates login credentials and logs user in.
    If login credentials are not valid, redirects to home page.
    :param request:
    :return: Renders login template with submitted form.
    """
    if request.method == "POST":
        form = AuthenticationForm(data=request.POST)
        if form.is_valid():
            # Returns User object.
            login(request, form.get_user())
            if "next" in request.POST:
                return redirect(request.POST.get("next"))
            return redirect("home")
    else:
        # Creates and displays empty form if method != POST
        form = AuthenticationForm()
    return render(request, 'login.html', {"form": form})


def logout_user(request):
    """
    Checks if form is being submitted (i.e., logout button is being pressed), and logs user out.
    Redirects user to home page after logging out.
    :param request:
    :return: redirects to home page.
    """
    if request.method == "POST":
        logout(request)
        return redirect("home")


def register_user(request):
    """
    Checks if form is being submitted (i.e., register button is being pressed).
    Creates a new user with the given input, if input is valid (i.e., username not already taken,
    both passwords match, and passwords pass the requirements.)
    :param request:
    :return: Renders registration template with submitted form.
    """
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            # Saves newly created user in database and logs user in.
            login(request, form.save())
            return redirect("home")
    else:
        form = UserCreationForm()
    return render(request, 'register.html', {"form": form})


@login_required(login_url="/login/")
# Only displays if a user is logged in.
def paint_collection(request):
    """

    :param request:
    :return:
    """
    return render(request, 'paint_collection.html')