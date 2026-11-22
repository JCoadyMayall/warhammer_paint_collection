from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("login/", views.login_user, name="login"),
    path("logout/", views.logout_user, name="logout"),
    path("register/", views.register_user, name="register"),
    path("paint_collection/", views.paint_collection, name="paint_collection"),
    path("search/results/", views.search_results, name="search_results"),
]