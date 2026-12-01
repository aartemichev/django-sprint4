from django.core.paginator import Paginator
from django.db.models import Count
from django.utils import timezone

PAGE_PAGINATOR = 10


def filter_published_posts(queryset):
    """Фильтрует queryset, оставляя только опубликованные посты."""
    return queryset.filter(
        is_published=True,
        category__is_published=True,
        pub_date__lte=timezone.now(),
    )


def annotate_comments_count(queryset):
    """Добавляет подсчет комментариев к постам и сортирует по дате."""
    return queryset.annotate(comment_count=Count("comments")).order_by(
        "-pub_date"
    )


def paginate_queryset(request, queryset, per_page=PAGE_PAGINATOR):
    """Возвращает объект страницы пагинации для переданного queryset."""
    paginator = Paginator(queryset, per_page)
    page_number = request.GET.get("page")
    return paginator.get_page(page_number)
