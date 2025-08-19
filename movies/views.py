from rest_framework import viewsets, filters
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.pagination import LimitOffsetPagination
from .models import Movie
from .serializers import MovieSerializer
from .filters import MovieFilter

class MoviePagination(LimitOffsetPagination):
    default_limit = 10  # default number of movies per page
    max_limit = 50

class MovieViewSet(viewsets.ModelViewSet):
    queryset = Movie.objects.all().order_by('release_date', '-rating')  # default ordering
    serializer_class = MovieSerializer
    filter_backends = [DjangoFilterBackend, filters.OrderingFilter]
    filterset_class = MovieFilter
    ordering_fields = ['release_date', 'rating']  # allow sorting by multiple fields
    pagination_class = MoviePagination
