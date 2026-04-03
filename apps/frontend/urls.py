from django.urls import path

from apps.frontend.views import home_view, movie_detail_view, movies_list_view

urlpatterns = [
    path("", home_view, name="home"),
    path("movies/", movies_list_view, name="movies-list-page"),
    path("movies/<slug:slug>/", movie_detail_view, name="movie-detail-page"),
]