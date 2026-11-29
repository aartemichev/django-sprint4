from django.shortcuts import render
from django.views.generic import TemplateView


class About(TemplateView):
    """Информация о проекте."""

    template_name = "pages/about.html"


class Rules(TemplateView):
    """Правила использования сайта."""

    template_name = "pages/rules.html"


def page_not_found(request, exception):
    """Кастомная страница ошибки 404."""
    return render(request, "pages/404.html", status=404)


def csrf_failure(request, reason=""):
    """Кастомная страница ошибки 403."""
    return render(request, "pages/403csrf.html", status=403)


def server_error(request):
    """Кастомная страница ошибки 500."""
    return render(request, "pages/500.html", status=500)
