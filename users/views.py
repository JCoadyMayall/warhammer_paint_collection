from django.contrib.auth import login, logout
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm
from django.shortcuts import render, redirect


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
            return redirect("paint_collection")
    else:
        # Creates and displays empty form if method != POST
        form = AuthenticationForm()
    return render(request, "login.html", {"form": form})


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
