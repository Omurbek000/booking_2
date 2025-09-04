# 📌 Импортируем модуль permissions из Django REST Framework
# Здесь находятся базовые классы и методы для настройки прав доступа к API
from rest_framework import permissions


# 🏨 Разрешение на создание отеля
class CheckCreateHotel(permissions.BasePermission):
    """
    Разрешает доступ к созданию отеля только пользователям с ролью 'ownerUser'.
    Наследуется от BasePermission и переопределяет метод has_permission.
    """
    def has_permission(self, request, view):
        # Возвращает True, если у пользователя роль 'ownerUser'
        # request.user — текущий авторизованный пользователь
        return request.user.user_role == 'ownerUser'


# 🛡 Разрешение на редактирование/удаление отеля
class CheckHotelOwner(permissions.BasePermission):
    """
    Разрешает доступ к изменению или удалению объекта (отеля)
    только если текущий пользователь является его владельцем.
    """
    def has_object_permission(self, request, view, obj):
        # Возвращает True, если пользователь — владелец объекта
        # obj.owner — поле модели Hotel, указывающее на владельца
        return request.user == obj.owner


# ⭐ Разрешение на создание отзыва
class CreateReview(permissions.BasePermission):
    """
    Разрешает оставлять отзывы только пользователям с ролью 'simpleUser'.
    """
    def has_permission(self, request, view):
        # Возвращает True, если у пользователя роль 'simpleUser'
        return request.user.user_role == 'simpleUser'
