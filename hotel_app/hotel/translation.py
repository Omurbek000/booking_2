# 📌 Импортируем модели, для которых будем настраивать мультиязычность
from .models import Country, City, Hotel, Room

# 📌 Импортируем базовый класс TranslationOptions и декоратор register из django-modeltranslation
# TranslationOptions — описывает, какие поля модели будут переведены
# @register — регистрирует модель для перевода
from modeltranslation.translator import TranslationOptions, register


# 🌍 Перевод для модели Country
@register(Country)  # Регистрируем модель Country для перевода
class ProductTranslationOptions(TranslationOptions):
    """
    Указываем, что поле country_name в модели Country должно поддерживать мультиязычность.
    После этого в базе появятся поля country_name_en, country_name_ru.
    """
    fields = ('country_name',)


# 🏙 Перевод для модели City
@register(City)  # Регистрируем модель City для перевода
class ProductTranslationOptions(TranslationOptions):
    """
    Указываем, что поле city_name в модели City должно поддерживать мультиязычность.
    После этого в базе появятся поля city_name_en, city_name_ru.
    """
    fields = ('city_name',)


# 🏨 Перевод для модели Hotel
@register(Hotel)  # Регистрируем модель Hotel для перевода
class ProductTranslationOptions(TranslationOptions):
    """
    Указываем, что поля hotel_name, hotel_descriptions и address в модели Hotel
    должны поддерживать мультиязычность.
    После этого в базе появятся поля hotel_name_en, hotel_name_ru и т.д.
    """
    fields = ('hotel_name', 'hotel_descriptions', 'address')


# 🚪 Перевод для модели Room
@register(Room)  # Регистрируем модель Room для перевода
class ProductTranslationOptions(TranslationOptions):
    """
    Указываем, что поле room_descriptions в модели Room должно поддерживать мультиязычность.
    После этого в базе появятся поля room_descriptions_en, room_descriptions_ru.
    """
    fields = ('room_descriptions',)
