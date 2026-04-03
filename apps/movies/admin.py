from django.contrib import admin

from apps.movies.models import Cast, Genre, Movie, Person


@admin.register(Genre)
class GenreAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "slug", "created_at")
    search_fields = ("name",)
    prepopulated_fields = {"slug": ("name",)}


@admin.register(Person)
class PersonAdmin(admin.ModelAdmin):
    list_display = ("id", "full_name", "birth_date", "created_at")
    search_fields = ("full_name",)
    prepopulated_fields = {"slug": ("full_name",)}


@admin.register(Movie)
class MovieAdmin(admin.ModelAdmin):
    list_display = ("id", "title", "status", "release_date", "created_at")
    list_filter = ("status", "genres")
    search_fields = ("title", "description")
    prepopulated_fields = {"slug": ("title",)}
    filter_horizontal = ("genres",)


@admin.register(Cast)
class CastAdmin(admin.ModelAdmin):
    list_display = ("id", "movie", "person", "role_name", "created_at")
    search_fields = ("movie__title", "person__full_name", "role_name")