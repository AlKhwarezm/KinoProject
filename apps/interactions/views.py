from rest_framework import generics, permissions

from apps.interactions.models import Favorite, Rating, Review, Watchlist
from apps.interactions.serializers import (
    FavoriteSerializer,
    RatingSerializer,
    ReviewSerializer,
    WatchlistSerializer,
)


class ReviewListCreateAPIView(generics.ListCreateAPIView):
    serializer_class = ReviewSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

    def get_queryset(self):
        queryset = Review.objects.select_related("user", "movie").filter(is_approved=True)
        movie_id = self.request.query_params.get("movie")

        if movie_id:
            queryset = queryset.filter(movie_id=movie_id)

        return queryset


class RatingListCreateAPIView(generics.ListCreateAPIView):
    serializer_class = RatingSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Rating.objects.select_related("user", "movie").filter(user=self.request.user)


class FavoriteListCreateAPIView(generics.ListCreateAPIView):
    serializer_class = FavoriteSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Favorite.objects.select_related("movie", "user").filter(user=self.request.user)


class FavoriteDestroyAPIView(generics.DestroyAPIView):
    serializer_class = FavoriteSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Favorite.objects.filter(user=self.request.user)


class WatchlistListCreateAPIView(generics.ListCreateAPIView):
    serializer_class = WatchlistSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Watchlist.objects.select_related("movie", "user").filter(user=self.request.user)


class WatchlistDestroyAPIView(generics.DestroyAPIView):
    serializer_class = WatchlistSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Watchlist.objects.filter(user=self.request.user)