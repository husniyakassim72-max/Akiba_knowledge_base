
import django_filters
from .models import Document


class DocumentFilter(django_filters.FilterSet):

    min_views = django_filters.NumberFilter(
        field_name='views',
        lookup_expr='gte'
    )

    tag = django_filters.CharFilter(
        field_name='tags__name',
        lookup_expr='iexact'
    )

    class Meta:
        model = Document
        fields = {
            'category': ['exact'],
            'is_published': ['exact'],
        }
