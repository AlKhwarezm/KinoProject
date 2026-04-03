from rest_framework import serializers

from apps.interactions.models import Favorite, Rating, Review, Watchlist


class ReviewSerializer(serializers.ModelSerializer):
    user_email = serializers.EmailField(source="user.email", read_only=True)

    class Meta:
        model = Review
        fields = (
            "id",
            "user_email",
            "movie",
            "text",
            "is_approved",
            "created_at",
        )
        read_only_fields = ("id", "user_email", "is_approved", "created_at")

    def create(self, validated_data):
        validated_data["user"] = self.context["request"].user
        return super().create(validated_data)


class RatingSerializer(serializers.ModelSerializer):
    user_email = serializers.EmailField(source="user.email", read_only=True)

    class Meta:
        model = Rating
        fields = (
            "id",
            "user_email",
            "movie",
            "score",
            "created_at",
        )
        read_only_fields = ("id", "user_email", "created_at")

    def validate(self, attrs):
        user = self.context["request"].user
        movie = attrs.get("movie")

        if self.instance is None and Rating.objects.filter(user=user, movie=movie).exists():
            raise serializers.ValidationError(
                {"detail": "You have already rated this movie."}
            )

        return attrs

    def create(self, validated_data):
        validated_data["user"] = self.context["request"].user
        return super().create(validated_data)


class FavoriteSerializer(serializers.ModelSerializer):
    user_email = serializers.EmailField(source="user.email", read_only=True)

    class Meta:
        model = Favorite
        fields = ("id", "user_email", "movie", "created_at")
        read_only_fields = ("id", "user_email", "created_at")

    def validate(self, attrs):
        user = self.context["request"].user
        movie = attrs.get("movie")

        if Favorite.objects.filter(user=user, movie=movie).exists():
            raise serializers.ValidationError(
                {"detail": "This movie is already in favorites."}
            )

        return attrs

    def create(self, validated_data):
        validated_data["user"] = self.context["request"].user
        return super().create(validated_data)


class WatchlistSerializer(serializers.ModelSerializer):
    user_email = serializers.EmailField(source="user.email", read_only=True)

    class Meta:
        model = Watchlist
        fields = ("id", "user_email", "movie", "created_at")
        read_only_fields = ("id", "user_email", "created_at")

    def validate(self, attrs):
        user = self.context["request"].user
        movie = attrs.get("movie")

        if Watchlist.objects.filter(user=user, movie=movie).exists():
            raise serializers.ValidationError(
                {"detail": "This movie is already in your watchlist."}
            )

        return attrs

    def create(self, validated_data):
        validated_data["user"] = self.context["request"].user
        return super().create(validated_data)