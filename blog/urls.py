from django.urls import path

from .views import (
    AuthorAPIView,
    CommentAPIView,

    PostListCreateView,
    PostDetailView,

    AuthorViewSet,
    PostViewSet
)

urlpatterns = [

    # APIView

    path(
        'authors/',
        AuthorAPIView.as_view()
    ),

    path(
        'comments/',
        CommentAPIView.as_view()
    ),

    path(
        'comments/<int:pk>/',
        CommentAPIView.as_view()
    ),

    # GenericAPIView

    path(
        'posts/',
        PostListCreateView.as_view()
    ),

    path(
        'posts/<int:pk>/',
        PostDetailView.as_view()
    ),

    # ModelViewSet

    path(
        'viewset/authors/',
        AuthorViewSet.as_view({
            'get': 'list',
            'post': 'create'
        })
    ),

    path(
        'viewset/authors/<int:pk>/',
        AuthorViewSet.as_view({
            'get': 'retrieve',
            'put': 'update',
            'delete': 'destroy'
        })
    ),

    path(
        'viewset/posts/',
        PostViewSet.as_view({
            'get': 'list',
            'post': 'create'
        })
    ),

    path(
        'viewset/posts/<int:pk>/',
        PostViewSet.as_view({
            'get': 'retrieve',
            'put': 'update',
            'delete': 'destroy'
        })
    ),
]