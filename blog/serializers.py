from rest_framework import serializers

from .models import (
    Author,
    Post,
    Comment
)


class AuthorSerializer(serializers.ModelSerializer):

    class Meta:
        model = Author
        fields = '__all__'


class PostSerializer(serializers.ModelSerializer):

    author = AuthorSerializer(read_only=True)

    class Meta:
        model = Post
        fields = '__all__'

    def validate_title(self, value):

        if len(value) < 3:

            raise serializers.ValidationError(
                "Title must be at least 3 characters."
            )

        return value


class CommentSerializer(serializers.ModelSerializer):

    class Meta:
        model = Comment
        fields = '__all__'