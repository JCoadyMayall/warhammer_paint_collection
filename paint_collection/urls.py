from django.urls import path
from . import views


urlpatterns = [
    path("", views.home, name="home"),
    path("paint_collection/", views.paint_collection, name="paint_collection"),
    path("search/results/", views.search_results, name="search_results"),
    path("added_paint/", views.added_paint, name="added_paint"),
]