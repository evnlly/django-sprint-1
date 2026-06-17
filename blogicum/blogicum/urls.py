"""Корневые маршруты проекта.

Здесь только админка и подключение urls.py из приложений blog и
pages через include — сами маршруты живут внутри приложений.
"""

from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path('admin/', admin.site.urls),
    path('pages/', include('pages.urls', namespace='pages')),
    path('', include('blog.urls', namespace='blog')),
]
