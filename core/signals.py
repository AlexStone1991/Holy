from django.db.models.signals import post_save, m2m_changed
from django.dispatch import receiver
from django.conf import settings
from django.db import transaction
import asyncio
import logging

# Импорты из core приложения
from core.models import Reviews
from core.mistral import is_bad_review
from core.telegram_bot import send_messages

logger = logging.getLogger(__name__)

api_key = settings.TELEGRAM_BOT_API_KEY
user_id = settings.TELEGRAM_USER_ID

@receiver(post_save, sender=Reviews)
def handle_new_review(sender, instance, created, **kwargs):
    """
    Основной обработчик для новых отзывов.
    """
    if created and not kwargs.get('raw', False):
        logger.info(f"💬 Обнаружен новый отзыв: {instance.id}")
        transaction.on_commit(lambda: process_review(instance))

def process_review(instance):
    """
    Асинхронная обработка отзыва: модерация + уведомление
    """
    try:
        logger.info(f"🔄 Начинаем обработку отзыва {instance.id}")
        
        # Обновляем статус на модерации
        Reviews.objects.filter(id=instance.id).update(status="ai_moderating")
        logger.info(f"📊 Статус отзыва {instance.id} изменен на ai_moderating")
        
        # Запускаем валидацию через AI
        is_bad = is_bad_review(instance.text)
        logger.info(f"🤖 Результат модерации отзыва {instance.id}: {'bad' if is_bad else 'good'}")
        
        if is_bad:
            # Отзыв плохой - отклоняем
            Reviews.objects.filter(id=instance.id).update(
                status="ai_rejected"
            )
            logger.info(f"❌ Отзыв {instance.id} отклонен")
        else:
            # Отзыв хороший - одобряем и публикуем
            Reviews.objects.filter(id=instance.id).update( 
                status="published"  # ПРАВИЛЬНОЕ имя поля!
            )
            logger.info(f"✅ Отзыв {instance.id} одобрен и опубликован")
        
        # Перезагружаем instance с обновленными данными
        updated_instance = Reviews.objects.get(id=instance.id)
        
        # Отправляем уведомление
        send_review_notification(updated_instance)
        
    except Exception as e:
        logger.error(f"💥 Ошибка при обработке отзыва {instance.id}: {e}")
        # В случае ошибки возвращаем в исходное состояние
        Reviews.objects.filter(id=instance.id).update(status="ai_moderating")

def send_review_notification(instance):
    """Функция для отправки уведомления об отзыве"""
    try:
        status_emoji = "✅" if instance.status == "published" else "❌" if instance.status == "ai_rejected" else "⏳"
        publication_status = "ОПУБЛИКОВАН" if instance.status == "published" else "НЕ ОПУБЛИКОВАН"
        
        tg_plain_message = f"""
=== НОВЫЙ ОТЗЫВ! {status_emoji} ===
Имя: {instance.client_name}
Рейтинг: {instance.rating} ⭐
Статус: {instance.get_status_display()}
Публикация: {publication_status}
Текст: {instance.text[:200]}{'...' if len(instance.text) > 200 else ''}
Подробнее: http://127.0.0.1:8000/admin/core/review/{instance.id}/change/
#отзыв #{instance.status}
"""
        asyncio.run(send_messages(api_key, tg_plain_message, user_id, None))
        logger.info(f"📨 Уведомление об отзыве {instance.id} отправлено в Telegram")
    except Exception as e:
        logger.error(f"❌ Ошибка отправки сообщения в Telegram: {e}")