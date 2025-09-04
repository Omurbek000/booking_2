from django.contrib import admin  # Импортируем модуль админки Django
from .models import *  # Импортируем все модели из текущего приложения
from modeltranslation.admin import TranslationAdmin  # Класс админки с поддержкой перевода полей


# 📌 Регистрируем модели Country и City в админке с поддержкой перевода
@admin.register(Country, City)
class ProductAdmin(TranslationAdmin):
    """
    Класс админки для моделей Country и City.
    Наследуется от TranslationAdmin, чтобы в админке можно было редактировать переводы полей.
    """
    class Media:
        # Подключаем JavaScript и CSS для вкладок перевода (modeltranslation)
        js = (
            'http://ajax.googleapis.com/ajax/libs/jquery/1.9.1/jquery.min.js',  # jQuery
            'http://ajax.googleapis.com/ajax/libs/jqueryui/1.10.2/jquery-ui.min.js',  # jQuery UI
            'modeltranslation/js/tabbed_translation_fields.js',  # Скрипт вкладок перевода
        )
        css = {
            'screen': ('modeltranslation/css/tabbed_translation_fields.css',),  # Стили вкладок перевода
        }


# 📌 Inline-редактор для изображений отеля
class HotelImageInline(admin.TabularInline):
    """
    Позволяет добавлять/редактировать изображения отеля прямо на странице редактирования отеля.
    """
    model = HotelImage  # Модель изображений отеля
    extra = 1  # Количество пустых форм для добавления новых записей


# 📌 Inline-редактор для изображений комнаты
class RoomImageInline(admin.TabularInline):
    """
    Позволяет добавлять/редактировать изображения комнаты прямо на странице редактирования комнаты.
    """
    model = RoomImage  # Модель изображений комнаты
    extra = 1  # Количество пустых форм для добавления новых записей


# 📌 Регистрируем модель Hotel в админке с поддержкой перевода и инлайнами изображений
@admin.register(Hotel)
class ProductAdmin(TranslationAdmin):
    """
    Класс админки для модели Hotel.
    Наследуется от TranslationAdmin для поддержки перевода полей.
    """
    inlines = [HotelImageInline]  # Встраиваем форму для изображений отеля
    class Media:
        # Подключаем JavaScript и CSS для вкладок перевода
        js = (
            'http://ajax.googleapis.com/ajax/libs/jquery/1.9.1/jquery.min.js',
            'http://ajax.googleapis.com/ajax/libs/jqueryui/1.10.2/jquery-ui.min.js',
            'modeltranslation/js/tabbed_translation_fields.js',
        )
        css = {
            'screen': ('modeltranslation/css/tabbed_translation_fields.css',),
        }


# 📌 Регистрируем модель Room в админке с поддержкой перевода и инлайнами изображений
@admin.register(Room)
class ProductAdmin(TranslationAdmin):
    """
    Класс админки для модели Room.
    Наследуется от TranslationAdmin для поддержки перевода полей.
    """
    inlines = [RoomImageInline]  # Встраиваем форму для изображений комнаты
    class Media:
        # Подключаем JavaScript и CSS для вкладок перевода
        js = (
            'http://ajax.googleapis.com/ajax/libs/jquery/1.9.1/jquery.min.js',
            'http://ajax.googleapis.com/ajax/libs/jqueryui/1.10.2/jquery-ui.min.js',
            'modeltranslation/js/tabbed_translation_fields.js',
        )
        css = {
            'screen': ('modeltranslation/css/tabbed_translation_fields.css',),
        }


# 📌 Регистрируем оставшиеся модели без кастомной админки
admin.site.register(UserProfile)  # Пользовательский профиль
admin.site.register(Review)       # Отзывы
admin.site.register(Booking)      # Бронирования
