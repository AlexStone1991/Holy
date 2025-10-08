from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator

class Reviews(models.Model):
    RATING_CHOICES = (
        (1, '1 - Ужасно'),
        (2, '2 - Плохо'),
        (3, '3 - Нормально'),
        (4, '4 - Хорошо'),
        (5, '5 - Отлично'),
    )

    STATUS_CHOICES = [
        ("new", "Новый"),
        ("ai_moderating", "Модерация ИИ"),
        ("ai_approved", "Одобрен ИИ"),
        ("ai_rejected", "Отклонен ИИ"),
        ("published", "Опубликован"),
        ("archived", "В архиве"),
    ]

    text = models.TextField(verbose_name="Текст отзыва")
    client_name = models.CharField(max_length=100, blank=True, verbose_name="Имя клиента")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата создания")
    rating = models.PositiveSmallIntegerField(choices=RATING_CHOICES, verbose_name="Рейтинг")
    status = models.CharField(max_length=50, choices=STATUS_CHOICES, default="new", verbose_name="Статус")

    def __str__(self):
        return f"Отзыв {self.id} - {self.client_name}"
    
    class Meta:
        verbose_name = "Отзыв"
        verbose_name_plural = "Отзывы"
        ordering = ['-created_at']