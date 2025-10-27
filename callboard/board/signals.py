# signals.py
from django.db.models.signals import post_save
from django.dispatch import receiver
from django.core.mail import send_mail
from django.conf import settings
from .models import Response

@receiver(post_save, sender=Response)
def notify_post_author_on_response(sender, instance, created, **kwargs):
    if created:
        post_author = instance.post.author
        if post_author.email:
            send_mail(
                subject='Новый отклик на ваше объявление',
                message=f'Пользователь {instance.author.username} оставил отклик на ваше объявление "{instance.post.title}".',
                from_email=settings.DEFAULT_FROM_EMAIL,
                recipient_list=[post_author.email],
                fail_silently=False,
            )

@receiver(post_save, sender=Response)
def notify_responder_on_accept(sender, instance, **kwargs):
    if instance.accepted and not instance._state.adding:  # проверка, что это обновление, а не создание
        responder = instance.author
        if responder.email:
            send_mail(
                subject='Ваш отклик принят!',
                message=f'Ваш отклик на объявление "{instance.post.title}" был принят автором.',
                from_email=settings.DEFAULT_FROM_EMAIL,
                recipient_list=[responder.email],
                fail_silently=False,
            )