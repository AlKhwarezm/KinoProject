from django.urls import path

from apps.movies.views import MovieDetailAPIView, MovieListAPIView

urlpatterns = [
    path("", MovieListAPIView.as_view(), name="movie-list"),
    path("<slug:slug>/", MovieDetailAPIView.as_view(), name="movie-detail"),
]