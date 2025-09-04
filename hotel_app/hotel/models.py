from django.contrib.auth.models import (
    AbstractUser,
)  # Базовая модель пользователя Django, которую можно расширять
from django.db import models  # Модуль для работы с моделями (ORM)
from phonenumber_field.modelfields import (
    PhoneNumberField,
)  # Поле для хранения телефонных номеров с валидацией
from django.core.validators import (
    MinValueValidator,
    MaxValueValidator,
)  # Валидаторы для числовых полей


# 🌍 Модель страны
class Country(models.Model):
    country_name = models.CharField(
        max_length=32, unique=True
    )  # Название страны, уникальное
    country_image = models.ImageField(
        upload_to="country_image/"
    )  # Изображение страны (загружается в media/country_image)

    def __str__(self):
        return f"{self.country_name}"  # Отображение в админке и при печати объекта


# 👤 Кастомная модель пользователя
class UserProfile(AbstractUser):
    ROLE_CHOICES = (
        ("simpleUser", "simpleUser"),  # Обычный пользователь
        ("ownerUser", "ownerUser"),  # Владелец отеля
    )
    country = models.ForeignKey(
        Country, on_delete=models.CASCADE, null=True, blank=True
    )  # Страна пользователя
    user_role = models.CharField(
        max_length=16, choices=ROLE_CHOICES, default="simpleUser"
    )  # Роль пользователя
    phone_number = PhoneNumberField(
        region="KG", null=True, blank=True
    )  # Телефон с кодом страны (Кыргызстан)
    age = models.PositiveSmallIntegerField(  # Возраст пользователя
        validators=[
            MinValueValidator(18),
            MaxValueValidator(70),
        ],  # Ограничение 18–70 лет
        null=True,
        blank=True,
    )

    def __str__(self):
        return f"{self.first_name}, {self.last_name}"  # Отображение имени и фамилии


# 🏙 Модель города
class City(models.Model):
    city_name = models.CharField(
        max_length=32, unique=True
    )  # Название города, уникальное

    def __str__(self):
        return f"{self.city_name}"


# 🏨 Модель отеля
class Hotel(models.Model):
    hotel_name = models.CharField(max_length=32)  # Название отеля
    owner = models.ForeignKey(
        UserProfile, on_delete=models.CASCADE
    )  # Владелец (пользователь)
    hotel_descriptions = models.TextField()  # Описание отеля
    country = models.ForeignKey(
        Country, on_delete=models.CASCADE, related_name="hotels"
    )  # Страна
    city = models.ForeignKey(
        City, on_delete=models.CASCADE, related_name="hotel_city"
    )  # Город
    address = models.CharField(max_length=64)  # Адрес
    hotel_stars = models.PositiveSmallIntegerField(  # Количество звёзд
        validators=[MinValueValidator(1), MaxValueValidator(5)]
    )
    hotel_video = models.FileField(
        upload_to="hotel_video/", null=True, blank=True
    )  # Видео отеля (опционально)
    created_date = models.DateTimeField(auto_now_add=True)  # Дата создания записи

    def __str__(self):
        return f"{self.hotel_name}, {self.country}-{self.city}"

    def get_avg_rating(self):
        """
        Возвращает средний рейтинг отеля на основе отзывов.
        Если отзывов нет — возвращает 0.
        """
        rating = self.reviews.all()
        if rating.exists():
            return round(sum([i.stars for i in rating]) / rating.count(), 2)
        return 0

    def get_count_people(self):
        """
        Возвращает количество отзывов (людей, оставивших отзыв).
        """
        return self.reviews.count()


# 🖼 Изображения отеля
class HotelImage(models.Model):
    hotel = models.ForeignKey(
        Hotel, on_delete=models.CASCADE, related_name="hotel_images"
    )  # Связь с отелем
    hotel_image = models.ImageField(
        upload_to="hotel_images/", null=True, blank=True
    )  # Фото отеля


# 🚪 Модель комнаты
class Room(models.Model):
    room_number = models.PositiveSmallIntegerField()  # Номер комнаты
    hotel_room = models.ForeignKey(
        Hotel, on_delete=models.CASCADE, related_name="rooms"
    )  # Отель, к которому относится
    TYPE_ROOM = (
        ("люкс", "люкс"),
        ("семейный", "семейный"),
        ("одноместный", "одноместный"),
        ("двухместный", "двухместный"),
    )
    room_type = models.CharField(max_length=16, choices=TYPE_ROOM)  # Тип комнаты
    STATUS_CHOICES = (
        ("свободен", "свободен"),
        ("забронирован", "забронирован"),
        ("занят", "занят"),
    )
    room_status = models.CharField(
        max_length=16, choices=STATUS_CHOICES
    )  # Статус комнаты
    room_price = models.PositiveSmallIntegerField()  # Цена за ночь
    all_includest = models.BooleanField(default=False)  # Всё включено
    room_descriptions = models.TextField()  # Описание комнаты

    def __str__(self):
        return f"{self.hotel_room}-{self.room_number}-{self.room_type}"


# 🖼 Изображения комнаты
class RoomImage(models.Model):
    room = models.ForeignKey(
        Room, on_delete=models.CASCADE, related_name="room_images"
    )  # Связь с комнатой
    room_image = models.ImageField(
        upload_to="room_images/", null=True, blank=True
    )  # Фото комнаты


# ⭐ Отзывы
class Review(models.Model):
    user_name = models.ForeignKey(UserProfile, on_delete=models.CASCADE)  # Автор отзыва
    hotel = models.ForeignKey(
        Hotel, on_delete=models.CASCADE, related_name="reviews"
    )  # Отель
    text = models.TextField()  # Текст отзыва
    stars = models.PositiveSmallIntegerField(  # Оценка от 1 до 10
        choices=[(i, str(i)) for i in range(1, 11)], null=True, blank=True
    )

    def __str__(self):
        return f"{self.user_name}-{self.hotel}-{self.stars}"


# 📅 Бронирования
class Booking(models.Model):
    hotel_book = models.ForeignKey(
        Hotel, on_delete=models.CASCADE
    )  # Забронированный отель
    room_book = models.ForeignKey(
        Room, on_delete=models.CASCADE
    )  # Забронированная комната
    user_book = models.ForeignKey(
        UserProfile, on_delete=models.CASCADE
    )  # Пользователь, сделавший бронь
    check_in = models.DateTimeField()  # Дата заезда
    check_out = models.DateTimeField()  # Дата выезда
    total_price = models.PositiveSmallIntegerField(default=0)  # Итоговая цена
    STATUS_BOOK_CHOICES = (("отменено", "отменено"), ("подверждено", "подверждено"))
    status_book = models.CharField(
        max_length=15, choices=STATUS_BOOK_CHOICES
    )  # Статус брони

    def __str__(self):
        return f"{self.user_book}-{self.hotel_book}-{self.room_book}-{self.status_book}"
