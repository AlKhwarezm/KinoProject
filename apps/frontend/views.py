from django.shortcuts import get_object_or_404, render

from apps.movies.models import Movie


def home_view(request):
    latest_movies = (
        Movie.objects.filter(status=Movie.StatusChoices.PUBLISHED)
        .prefetch_related("genres")
        .order_by("-created_at")[:6]
    )
    return render(request, "frontend/home.html", {"latest_movies": latest_movies})


def movies_list_view(request):
    movies = (
        Movie.objects.filter(status=Movie.StatusChoices.PUBLISHED)
        .prefetch_related("genres")
        .order_by("-created_at")
    )
    return render(request, "frontend/movies_list.html", {"movies": movies})


def movie_detail_view(request, slug):
    movie = get_object_or_404(
        Movie.objects.prefetch_related("genres", "cast_members__person"),
        slug=slug,
        status=Movie.StatusChoices.PUBLISHED,
    )
    return render(request, "frontend/movie_detail.html", {"movie": movie})

