from rest_framework import serializers

from apps.movies.models import Cast, Genre, Movie, Person


class GenreSerializer(serializers.ModelSerializer):
    class Meta:
        model = Genre
        fields = ("id", "name", "slug")


class PersonSerializer(serializers.ModelSerializer):
    class Meta:
        model = Person
        fields = ("id", "full_name", "slug", "bio", "birth_date")


class CastSerializer(serializers.ModelSerializer):
    person = PersonSerializer(read_only=True)

    class Meta:
        model = Cast
        fields = ("id", "person", "role_name")


class MovieListSerializer(serializers.ModelSerializer):
    genres = GenreSerializer(many=True, read_only=True)
    average_rating = serializers.FloatField(read_only=True)
    ratings_count = serializers.IntegerField(read_only=True)
    reviews_count = serializers.IntegerField(read_only=True)

    class Meta:
        model = Movie
        fields = (
            "id",
            "title",
            "slug",
            "release_date",
            "duration",
            "country",
            "status",
            "genres",
            "average_rating",
            "ratings_count",
            "reviews_count",
            "created_at",
        )


class MovieDetailSerializer(serializers.ModelSerializer):
    genres = GenreSerializer(many=True, read_only=True)
    cast_members = CastSerializer(many=True, read_only=True)
    average_rating = serializers.FloatField(read_only=True)
    ratings_count = serializers.IntegerField(read_only=True)
    reviews_count = serializers.IntegerField(read_only=True)

    class Meta:
        model = Movie
        fields = (
            "id",
            "title",
            "slug",
            "description",
            "release_date",
            "duration",
            "country",
            "status",
            "genres",
            "cast_members",
            "average_rating",
            "ratings_count",
            "reviews_count",
            "created_at",
            "updated_at",
        )