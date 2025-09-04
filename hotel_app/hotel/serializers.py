# 📦 Импортируем необходимые модули
from rest_framework import serializers
from .models import *  # Импортируем все модели из текущего приложения
from django.contrib.auth.models import User
from rest_framework_simplejwt.tokens import RefreshToken  # Для генерации JWT токенов
from django.contrib.auth import authenticate  # Для проверки логина/пароля
from tokenize import TokenError  # Для обработки ошибок токена


# 👤 Сериализатор для регистрации пользователя
class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ['username', 'email', 'password', 'user_role']
        extra_kwargs = {'password': {'write_only': True}}  # Пароль не возвращаем в ответе

    def create(self, validate_data):
        # Создаём пользователя через кастомный метод create_user
        return UserProfile.objects.create_user(**validate_data)

    def to_representation(self, instance):
        # При возврате данных сразу выдаём access и refresh токены
        refresh = RefreshToken.for_user(instance)
        return {
            'user': {
                'username': instance.username,
                'email': instance.email,
            },
            'access': str(refresh.access_token),
            'refresh': str(refresh)
        }


# 🔑 Сериализатор для авторизации
class LoginSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField(write_only=True)

    def validate(self, data):
        # Проверяем, существует ли пользователь
        user = UserProfile.objects.filter(username=data.get('username')).first()
        if not user:
            raise serializers.ValidationError("Пользователь с таким username не найден")
        # Проверяем пароль
        user = authenticate(username=user.username, password=data.get('password'))
        if not user:
            raise serializers.ValidationError("Неверные учетные данные")
        return user

    def to_representation(self, instance):
        # Возвращаем токены при успешном входе
        refresh = RefreshToken.for_user(instance)
        return {
            'user': {
                'username': instance.username,
                'email': instance.email,
            },
            'access': str(refresh.access_token),
            'refresh': str(refresh),
        }


# 🚪 Сериализатор для выхода (logout)
class LogoutSerializer(serializers.Serializer):
    refresh = serializers.CharField(required=True)

    def validate(self, data):
        # Проверяем, что refresh токен валидный
        try:
            RefreshToken(data.get('refresh'))
            return data
        except TokenError:
            raise serializers.ValidationError({'detail': 'Недействительный токен.'})

    def save(self):
        # Добавляем токен в blacklist
        token = RefreshToken(self.validated_data['refresh'])
        token.blacklist()


# 📄 Прочие сериализаторы для моделей
class UserProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = '__all__'


class CountryUserSerializer(serializers.ModelSerializer):
    class Meta:
        model = Country
        fields = ['country_name', 'country_image']


class UserProfileCountrySerializer(serializers.ModelSerializer):
    country = CountryUserSerializer()
    class Meta:
        model = UserProfile
        fields = ['username', 'country']


class UserProfileSimpleSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ['first_name', 'last_name']


class CountrySimpleSerializer(serializers.ModelSerializer):
    class Meta:
        model = Country
        fields = ['country_name']


class CitySimpleSerializer(serializers.ModelSerializer):
    class Meta:
        model = City
        fields = ['city_name']


class HotelImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = HotelImage
        fields = ['hotel_image']


class RoomImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = RoomImage
        fields = ['room_image']


# ⭐ Сериализатор отзывов
class ReviewSerializer(serializers.ModelSerializer):
    user_name = UserProfileCountrySerializer()
    class Meta:
        model = Review
        fields = ['user_name', 'text', 'stars']

    def create(self, validate_data):
        return Review.objects.create(**validate_data)


# 🏠 Сериализаторы комнат
class RoomListSerializer(serializers.ModelSerializer):
    room_images = RoomImageSerializer(many=True, read_only=True)
    class Meta:
        model = Room
        fields = ['id', 'room_number', 'room_type', 'room_status', 'room_price', 'room_images']


class RoomDetailSerializer(serializers.ModelSerializer):
    room_images = RoomImageSerializer(many=True, read_only=True)
    class Meta:
        model = Room
        fields = ['room_number', 'hotel_room', 'room_type', 'room_status', 'room_price',
                  'room_images', 'all_includest', 'room_descriptions']


class RoomSerializer(serializers.ModelSerializer):
    class Meta:
        model = Room
        fields = '__all__'


# 🏨 Сериализаторы отелей
class HotelListSerializer(serializers.ModelSerializer):
    hotel_images = HotelImageSerializer(many=True, read_only=True)
    city = CitySimpleSerializer()
    avg_rating = serializers.SerializerMethodField()
    count_people = serializers.SerializerMethodField()

    class Meta:
        model = Hotel
        fields = ['id', 'hotel_name', 'city', 'address', 'hotel_stars', 'hotel_images', 'avg_rating', 'count_people']

    def get_avg_rating(self, obj):
        return obj.get_avg_rating()

    def get_count_people(self, obj):
        return obj.get_count_people()


class HotelDetailSerializer(serializers.ModelSerializer):
    rooms = RoomListSerializer(many=True, read_only=True)
    avg_rating = serializers.SerializerMethodField()
    count_people = serializers.SerializerMethodField()
    owner = UserProfileSimpleSerializer()
    country = CountrySimpleSerializer()
    city = CitySimpleSerializer()
    hotel_images = HotelImageSerializer(many=True, read_only=True)
    reviews = ReviewSerializer(many=True, read_only=True)

    class Meta:
        model = Hotel
        fields = ['hotel_name', 'owner', 'hotel_descriptions', 'country', 'city', 'address', 'hotel_stars',
                  'hotel_images', 'hotel_video', 'created_date', 'rooms', 'reviews', 'avg_rating', 'count_people']

    def get_avg_rating(self, obj):
        return obj.get_avg_rating()

    def get_count_people(self, obj):
        return obj.get_count_people()


class HotelSerializer(serializers.ModelSerializer):
    class Meta:
        model = Hotel
        fields = '__all__'


# 📅 Бронирования
class BookingSerializer(serializers.ModelSerializer):
    class Meta:
        model = Booking
        fields = '__all__'


# 🌍 Страны и города
class CountryListSerializer(serializers.ModelSerializer):
    hotels = HotelListSerializer(many=True, read_only=True)
    class Meta:
        model = Country
        fields = ['country_name', 'hotels']


class CityListSerializer(serializers.ModelSerializer):
    hotel_city = HotelListSerializer(many=True, read_only=True)
    class Meta:
        model = City
        fields = ['city_name', 'hotel_city']
