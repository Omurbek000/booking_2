from django.shortcuts import render

# Create your views here.
# 📦 Импорты из DRF
from rest_framework import (
    viewsets,
    generics,
    status,
)  # viewsets — для CRUD через ModelViewSet, generics — готовые классы APIView, status — HTTP-коды
from rest_framework.views import APIView  # Базовый класс для кастомных APIView

# 📦 Импорты моделей и сериализаторов
from .models import *  # Все модели приложения
from .serializers import *  # Все сериализаторы приложения

# 📦 Фильтрация и сортировка
from django_filters.rest_framework import DjangoFilterBackend  # Поддержка фильтрации
from rest_framework.filters import SearchFilter, OrderingFilter  # Поиск и сортировка

# 📦 Кастомные фильтры, пагинация и permissions
from .filters import HotelFilter, RoomFilter  # Фильтры для отелей и комнат
from .paginations import HotelNumberPagination  # Кастомная пагинация
from .permissions import (
    CheckCreateHotel,
    CheckHotelOwner,
    CreateReview,
)  # Права доступа

# 📦 Ответы и JWT
from rest_framework.response import Response  # Формирование HTTP-ответов
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
)  # Базовый класс для получения токенов
from rest_framework_simplejwt.tokens import RefreshToken  # Работа с refresh-токенами


# 👤 Регистрация пользователя
class RegisterView(generics.CreateAPIView):
    serializer_class = UserSerializer  # Используем сериализатор для регистрации

    def create(self, request, *args, **kwargs):
        # Переопределяем метод create, чтобы вернуть токены сразу после регистрации
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)  # Проверка данных
        user = serializer.save()  # Создание пользователя
        return Response(serializer.data, status=status.HTTP_201_CREATED)


# 🔑 Логин пользователя (JWT)
class CustomLoginView(TokenObtainPairView):
    serializer_class = LoginSerializer  # Кастомный сериализатор логина

    def post(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        try:
            serializer.is_valid(raise_exception=True)  # Проверка данных
        except Exception:
            return Response(
                {"detail": " неверные учетные данные"},
                status=status.HTTP_401_UNAUTHORIZED,
            )
        user = serializer.validated_data
        return Response(serializer.data, status=status.HTTP_200_OK)


# 🚪 Логаут пользователя (блокировка refresh-токена)
class LogoutView(APIView):
    def post(self, request):
        try:
            refresh_token = request.data.get(
                "refresh"
            )  # Получаем refresh-токен из запроса
            if not refresh_token:
                return Response(
                    {"detail": "Refresh токен не предоставлен."},
                    status=status.HTTP_400_BAD_REQUEST,
                )
            token = RefreshToken(refresh_token)
            token.blacklist()  # Добавляем токен в blacklist
            return Response({"detail": "Вы успешно вышли."}, status=status.HTTP_200_OK)
        except TokenError as e:
            return Response(
                {"detail": "Недействительный токен."},
                status=status.HTTP_400_BAD_REQUEST,
            )


# 👤 Список профилей (только текущий пользователь)
class UserProfileListAPIView(generics.ListAPIView):
    queryset = UserProfile.objects.all()
    serializer_class = UserProfileSerializer

    def get_queryset(self):
        return UserProfile.objects.filter(
            id=self.request.user.id
        )  # Возвращаем только свой профиль


# 👤 Детали профиля (только свой)
class UserProfileDetailAPIView(generics.RetrieveUpdateDestroyAPIView):
    queryset = UserProfile.objects.all()
    serializer_class = UserProfileSerializer

    def get_queryset(self):
        return UserProfile.objects.filter(id=self.request.user.id)


# 🌍 Список стран
class CountryListAPIView(generics.ListAPIView):
    queryset = Country.objects.all()
    serializer_class = CountrySimpleSerializer


# 🌍 Детали страны
class CountryDetailAPIView(generics.RetrieveAPIView):
    queryset = Country.objects.all()
    serializer_class = CountryListSerializer


# 🏙 Список городов
class CityListAPIView(generics.ListAPIView):
    queryset = City.objects.all()
    serializer_class = CitySimpleSerializer


# 🏙 Детали города
class CityDetailAPIView(generics.RetrieveAPIView):
    queryset = City.objects.all()
    serializer_class = CityListSerializer


# 🏨 Список отелей с фильтрацией, поиском и пагинацией
class HotelListAPIView(generics.ListAPIView):
    queryset = Hotel.objects.all()
    serializer_class = HotelListSerializer
    filter_backends = [
        DjangoFilterBackend,
        OrderingFilter,
        SearchFilter,
    ]  # Подключаем фильтры
    filterset_class = HotelFilter  # Кастомный фильтр
    ordering_fields = ["hotel_stars"]  # Поля для сортировки
    search_fields = ["hotel_name"]  # Поля для поиска
    pagination_class = HotelNumberPagination  # Пагинация


# 🏨 Детали отеля
class HotelDetailAPIView(generics.RetrieveAPIView):
    queryset = Hotel.objects.all()
    serializer_class = HotelDetailSerializer


# 🏨 Создание отеля (только для владельцев)
class HotelCreateAPIView(generics.CreateAPIView):
    serializer_class = HotelSerializer
    permission_classes = [CheckCreateHotel]  # Проверка роли пользователя


# 🏨 Редактирование/удаление отеля (только владелец)
class HotelEDITAPIView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Hotel.objects.all()
    serializer_class = HotelSerializer
    permission_classes = [CheckHotelOwner, CheckCreateHotel]

    def get_queryset(self):
        return Hotel.objects.filter(owner=self.request.user)  # Только свои отели


# 🚪 Список комнат с фильтрацией и поиском
class RoomListAPIView(generics.ListAPIView):
    queryset = Room.objects.all()
    serializer_class = RoomListSerializer
    filter_backends = [DjangoFilterBackend, OrderingFilter, SearchFilter]
    filterset_class = RoomFilter
    ordering_fields = ["room_price"]
    search_fields = ["room_number"]


# 🚪 Детали комнаты
class RoomDetailAPIView(generics.RetrieveAPIView):
    queryset = Room.objects.all()
    serializer_class = RoomDetailSerializer


# 🚪 Создание комнаты (только для владельцев)
class RoomCreateAPIView(generics.CreateAPIView):
    serializer_class = RoomSerializer
    permission_classes = [CheckCreateHotel]


# 🚪 Редактирование/удаление комнаты (только владелец)
class RoomEDITAPIView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Room.objects.all()
    serializer_class = RoomSerializer
    permission_classes = [CheckHotelOwner, CheckCreateHotel]

    def get_queryset(self):
        return Room.objects.filter(owner=self.request.user)  # Только свои комнаты


# ⭐ ViewSet для отзывов
class ReviewViewSet(viewsets.ModelViewSet):
    queryset = Review.objects.all()
    serializer_class = ReviewSerializer
    permission_classes = [CreateReview]  # Только simpleUser может создавать


# 📅 ViewSet для бронирований
class BookingViewSet(viewsets.ModelViewSet):
    queryset = Booking.objects.all()
    serializer_class = BookingSerializer
