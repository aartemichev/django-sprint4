
from django.utils import timezone


def filter_published_posts(queryset):
    """Фильтрует queryset, оставляя только опубликованные посты."""
    return queryset.filter(
        is_published=True,
        category__is_published=True,
        pub_date__lte=timezone.now(),
    )
