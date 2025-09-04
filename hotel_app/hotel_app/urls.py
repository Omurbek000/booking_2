"""
URL configuration for my_site project.

Этот файл отвечает за маршрутизацию (routing) — связывает URL-адреса с обработчиками (views).
"""

# 📌 Импорт функции i18n_patterns — позволяет добавлять поддержку мультиязычных URL
from django.conf.urls.i18n import i18n_patterns

# 📌 Импорт админки Django
from django.contrib import admin

# 📌 Основные функции для маршрутизации
from django.urls import path, include

# 📌 Доступ к настройкам проекта
from django.conf import settings

# 📌 Для обслуживания медиафайлов в режиме разработки
from django.conf.urls.static import static

# 📌 drf_yasg — генератор документации Swagger/OpenAPI
from drf_yasg.views import get_schema_view
from drf_yasg import openapi

# 📌 Классы разрешений DRF
from rest_framework import permissions

# 📌 Повторный импорт settings (необязателен, но не мешает)
from django.conf import settings


# 📄 Создаём объект schema_view — это конфигурация Swagger UI
schema_view = get_schema_view(
    openapi.Info(
        title="Booking.com",  # Заголовок документации
        default_version="v1",  # Версия API
    ),
    public=True,  # Доступна без авторизации
    permission_classes=(permissions.AllowAny,),  # Любой может просматривать
)


# 📌 Основной список маршрутов
urlpatterns = i18n_patterns(  # i18n_patterns — добавляет поддержку языков в URL (например, /en/, /ru/)
    path("admin/", admin.site.urls),  # Панель администратора Django
    path("", include("hotel.urls")),  # Подключаем маршруты из приложения hotel_app
    path(
        "docs/",  # URL для документации API
        schema_view.with_ui("swagger", cache_timeout=0),  # Swagger UI
        name="schema-swagger-ui",
    ),
    path(
        "accounts/", include("allauth.urls")
    ),  # Маршруты для входа через Google/GitHub (django-allauth)
) + static(
    settings.MEDIA_URL, document_root=settings.MEDIA_ROOT
)
# 📌 static(...) — добавляет возможность отдавать медиафайлы (MEDIA_URL) в режиме разработки
