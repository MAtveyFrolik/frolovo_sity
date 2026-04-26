import django_filters
from .models import Appeal


class AppealFilter(django_filters.FilterSet):
    """Filter for appeals: by status, category, date range, and search."""

    status = django_filters.CharFilter(field_name='status', lookup_expr='exact')
    category = django_filters.NumberFilter(field_name='category_id', lookup_expr='exact')
    created_after = django_filters.DateTimeFilter(field_name='created_at', lookup_expr='gte')
    created_before = django_filters.DateTimeFilter(field_name='created_at', lookup_expr='lte')
    search = django_filters.CharFilter(method='search_filter')

    class Meta:
        model = Appeal
        fields = ['status', 'category', 'created_after', 'created_before']

    def search_filter(self, queryset, name, value):
        return queryset.filter(
            models.Q(title__icontains=value) | models.Q(content__icontains=value)
        )


# Import models.Q for search
from django.db import models
