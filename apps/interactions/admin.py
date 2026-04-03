from django.contrib import admin

from apps.interactions.models import Favorite, Rating, Review, Watchlist


@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ("id", "user", "movie", "is_approved", "created_at")
    list_filter = ("is_approved", "created_at")
    search_fields = ("user__email", "movie__title", "text")


@admin.register(Rating)
class RatingAdmin(admin.ModelAdmin):
    list_display = ("id", "user", "movie", "score", "created_at")
    list_filter = ("score", "created_at")
    search_fields = ("user__email", "movie__title")


@admin.register(Favorite)
class FavoriteAdmin(admin.ModelAdmin):
    list_display = ("id", "user", "movie", "created_at")
    search_fields = ("user__email", "movie__title")


@admin.register(Watchlist)
class WatchlistAdmin(admin.ModelAdmin):
    list_display = ("id", "user", "movie", "created_at")
    search_fields = ("user__email", "movie__title")