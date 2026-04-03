from django.urls import path

from apps.interactions.views import (
    FavoriteDestroyAPIView,
    FavoriteListCreateAPIView,
    RatingListCreateAPIView,
    ReviewListCreateAPIView,
    WatchlistDestroyAPIView,
    WatchlistListCreateAPIView,
)

urlpatterns = [
    path("reviews/", ReviewListCreateAPIView.as_view(), name="review-list-create"),
    path("ratings/", RatingListCreateAPIView.as_view(), name="rating-list-create"),
    path("favorites/", FavoriteListCreateAPIView.as_view(), name="favorite-list-create"),
    path("favorites/<int:pk>/", FavoriteDestroyAPIView.as_view(), name="favorite-delete"),
    path("watchlist/", WatchlistListCreateAPIView.as_view(), name="watchlist-list-create"),
    path("watchlist/<int:pk>/", WatchlistDestroyAPIView.as_view(), name="watchlist-delete"),
]