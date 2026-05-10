from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from rest_framework.generics import GenericAPIView

from rest_framework.mixins import (
    ListModelMixin,
    CreateModelMixin,
    RetrieveModelMixin,
    UpdateModelMixin,
    DestroyModelMixin
)

from rest_framework.viewsets import ModelViewSet

from .models import (
    Author,
    Post,
    Comment
)

from .serializers import (
    AuthorSerializer,
    PostSerializer,
    CommentSerializer
)


# APIView

class AuthorAPIView(APIView):

    def get(self, request):

        authors = Author.objects.all()

        serializer = AuthorSerializer(
            authors,
            many=True
        )

        return Response(serializer.data)

    def post(self, request):

        serializer = AuthorSerializer(
            data=request.data
        )

        if serializer.is_valid():

            serializer.save()

            return Response(
                serializer.data,
                status=status.HTTP_201_CREATED
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )


class CommentAPIView(APIView):

    def get(self, request):

        comments = Comment.objects.all()

        serializer = CommentSerializer(
            comments,
            many=True
        )

        return Response(serializer.data)

    def delete(self, request, pk):

        try:
            comment = Comment.objects.get(pk=pk)

        except Comment.DoesNotExist:

            return Response(
                {"error": "Comment not found"},
                status=status.HTTP_404_NOT_FOUND
            )

        comment.delete()

        return Response(
            {"message": "Comment deleted"},
            status=status.HTTP_204_NO_CONTENT
        )


# GenericAPIView + Mixins

class PostListCreateView(
    GenericAPIView,
    ListModelMixin,
    CreateModelMixin
):

    queryset = Post.objects.all()

    serializer_class = PostSerializer

    def get(self, request):

        return self.list(request)

    def post(self, request):

        return self.create(request)


class PostDetailView(
    GenericAPIView,
    RetrieveModelMixin,
    UpdateModelMixin,
    DestroyModelMixin
):

    queryset = Post.objects.all()

    serializer_class = PostSerializer

    def get(self, request, pk):

        return self.retrieve(request, pk=pk)

    def put(self, request, pk):

        return self.update(request, pk=pk)

    def delete(self, request, pk):

        return self.destroy(request, pk=pk)


# ModelViewSet

class AuthorViewSet(ModelViewSet):

    queryset = Author.objects.all()

    serializer_class = AuthorSerializer


class PostViewSet(ModelViewSet):

    queryset = Post.objects.all()

    serializer_class = PostSerializer