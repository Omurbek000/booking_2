from  django.urls import path, include  # Импортируем функции для описания маршрутов и подключения других конфигураций URL
from .views import *                   # Импортируем все вьюхи (APIView, ViewSet и т.д.) из текущего приложения
from rest_framework import routers     # Импорт роутеров DRF для автоматической генерации URL для ViewSet'ов


# 🔁 Создаём роутер, который автоматически сформирует набор REST-маршрутов для ViewSet'ов
router = routers.SimpleRouter()  # SimpleRouter создаёт базовые маршруты: list, retrieve, create, update, delete

# Регистрируем ViewSet для отзывов.
# basename='review' — используется для имён маршрутов (например, review-list, review-detail)
# Итоговые эндпоинты от роутера:
#   - /review/        (GET: список, POST: создать)
#   - /review/{id}/   (GET: детали, PUT/PATCH: обновить, DELETE: удалить)
router.register(r'review', ReviewViewSet, basename='review'),

# Регистрируем ViewSet для бронирований — аналогично обзорам.
# Эндпоинты от роутера:
#   - /booking/
#   - /booking/{id}/
# Обрати внимание: запятая в конце строки делает выражение кортежем, но регистрация уже происходит за счёт вызова метода.
router.register(r'booking', BookingViewSet, basename='booking'),


# 📚 Явно описанные маршруты приложения (кроме тех, что генерирует роутер)
urlpatterns = [
    # Встраиваем в корень все URL, которые сгенерировал DRF-роутер для ViewSet'ов (review, booking)
    path('', include(router.urls)),

    # 🔐 Аутентификация (кастомные эндпоинты)
    # Важно: здесь пути заданы без завершающего слэша — клиент должен вызывать /register, /login, /logout
    path('register', RegisterView.as_view(), name='register'),       # Регистрация пользователя (POST)
    path('login', CustomLoginView.as_view(), name='login'),          # Вход и выдача JWT (POST)
    path('logout', LogoutView.as_view(), name='logout'),             # Выход, blacklist refresh-токена (POST)

    # 🏨 Отели
    path('hotels/', HotelListAPIView.as_view(), name='hotels-list'),                # Список отелей (GET), возможно фильтрация
    path('hotels/<int:pk>/', HotelDetailAPIView.as_view(), name='hotels-detail'),   # Детали конкретного отеля по id (GET)
    path('hotels/create/', HotelCreateAPIView.as_view(), name='hotel-create'),      # Создание отеля (POST)
    path('hotels/create/<int:pk>/', HotelEDITAPIView.as_view(), name='hotel-edit'), # Редактирование/удаление отеля (обычно PUT/PATCH/DELETE)

    # 🚪 Комнаты
    path('rooms/', RoomListAPIView.as_view(), name='room-list'),                    # Список комнат (GET)
    path('rooms/<int:pk>/', RoomDetailAPIView.as_view(), name='room-detail'),       # Детали комнаты по id (GET)
    path('rooms/create/', RoomCreateAPIView.as_view(), name='room-create'),         # Создание комнаты (POST)
    path('rooms/create/<int:pk>/', RoomEDITAPIView.as_view(), name='room-edit'),    # Редактирование/удаление комнаты (PUT/PATCH/DELETE)

    # 🌍 Страны
    path('country/', CountryListAPIView.as_view(), name='country-list'),            # Список стран (GET)
    path('country/<int:pk>/', CountryDetailAPIView.as_view(), name='country-detail'),# Детали страны (GET)

    # 🏙 Города
    path('city/', CityListAPIView.as_view(), name='city-list'),                      # Список городов (GET)
    path('city/<int:pk>/', CityDetailAPIView.as_view(), name='city-detail'),         # Детали города (GET)

    # 👤 Пользователи
    path('user/', UserProfileListAPIView.as_view(), name='user-list'),               # Список пользователей (GET)
    path('user/<int:pk>/', UserProfileDetailAPIView.as_view(), name='user-detail'),  # Детали пользователя (GET)
]

# Примечания по навигации и неймингу:
# - name='...' в path даёт уникальное имя маршруту для reverse() и {% url %} в шаблонах (например, 'hotels-list').
# - Сегмент <int:pk> — это конвертер пути: ожидается целое число, которое передаётся во вью как аргумент pk.
# - Генерируемые роутером имена маршрутов используют basename: например, 'review-list', 'review-detail', что удобно для reverse().
# - Микс из ViewSet (через роутер) и APIView (через path) позволяет сочетать автоматические REST-маршруты и кастомные эндпоинты.
