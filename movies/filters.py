import django_filters
from .models import Movie

class MovieFilter(django_filters.FilterSet):
    release_date_min = django_filters.DateFilter(field_name="release_date", lookup_expr='gte')
    release_date_max = django_filters.DateFilter(field_name="release_date", lookup_expr='lte')
    rating_min = django_filters.NumberFilter(field_name="rating", lookup_expr='gte')
    rating_max = django_filters.NumberFilter(field_name="rating", lookup_expr='lte')

    class Meta:
        model = Movie
        fields = ['genre', 'release_date_min', 'release_date_max', 'rating_min', 'rating_max']
