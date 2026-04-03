from django.db.models import Avg, Count
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework import filters, generics

from apps.movies.models import Movie
from apps.movies.serializers import MovieDetailSerializer, MovieListSerializer


class MovieListAPIView(generics.ListAPIView):
    serializer_class = MovieListSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ["status", "country", "genres__slug"]
    search_fields = ["title", "description", "country"]
    ordering_fields = ["created_at", "release_date", "duration", "title"]
    ordering = ["-created_at"]

    def get_queryset(self):
        return (
            Movie.objects.prefetch_related("genres")
            .annotate(
                average_rating=Avg("ratings__score"),
                ratings_count=Count("ratings", distinct=True),
                reviews_count=Count("reviews", distinct=True),
            )
            .filter(status=Movie.StatusChoices.PUBLISHED)
        )


class MovieDetailAPIView(generics.RetrieveAPIView):
    serializer_class = MovieDetailSerializer
    lookup_field = "slug"

    def get_queryset(self):
        return (
            Movie.objects.prefetch_related("genres", "cast_members__person")
            .annotate(
                average_rating=Avg("ratings__score"),
                ratings_count=Count("ratings", distinct=True),
                reviews_count=Count("reviews", distinct=True),
            )
            .filter(status=Movie.StatusChoices.PUBLISHED)
        )