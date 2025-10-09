# core/context_processors.py
from django.urls import reverse


def menu_items(request):
    """
    Контекстный процессор для добавления меню в контекст шаблонов.
    """
    menu = [
        {
            "name": "Главная",
            "url": reverse("landing") + "#top",
            "icon_class": "bi-house",
        },
        {
            "name": "О нас",
            "url": reverse("about"),
            "icon_class": "bi-person",
        },
        {
            "name": "Репертуар",
            "url": reverse("track_list") + "#top",
            "icon_class": "bi-house",
        },
        {
            "name": "Отзывы",
            "url": reverse("landing") + "#reviews",
            "icon_class": "bi-chat-dots",
        },
    ]


    return {"menu_items": menu}
