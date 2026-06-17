"""Вьюхи приложения pages.

Тут только статичные страницы — "о проекте" и "правила".
Никакой логики не нужно, просто отдаём готовый html.
"""

from django.shortcuts import render


def about(request):
    """Страница "о проекте"."""
    return render(request, 'pages/about.html')


def rules(request):
    """Страница с правилами."""
    return render(request, 'pages/rules.html')
