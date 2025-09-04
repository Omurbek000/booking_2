# 📌 Импортируем базовый класс пагинации из Django REST Framework
# PageNumberPagination — это стандартный способ разбивать результаты API на страницы
from rest_framework.pagination import PageNumberPagination


# 🏨 Кастомный класс пагинации для списка отелей
class HotelNumberPagination(PageNumberPagination):
    """
    Этот класс задаёт правила постраничного вывода данных в API.
    Наследуется от PageNumberPagination, чтобы переопределить стандартные параметры.
    """

    # 📄 Количество объектов на одной странице по умолчанию
    page_size = 3

    # 🔄 Параметр в URL, с помощью которого клиент может сам указать размер страницы
    # Пример: /hotels/?page_size=5
    page_size_query_param = 'page_size'

    # 🚫 Максимальное количество объектов на странице (даже если клиент запросит больше)
    max_page_size = 10
