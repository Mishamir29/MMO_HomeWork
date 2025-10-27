from django.db import models

# news/models.py или board/models.py — в зависимости от названия приложения
from django.db import models
from django.contrib.auth.models import User
from django.core.validators import RegexValidator
from django.urls import reverse

CATEGORY_CHOICES = [
    ('TANK', 'Танки'),
    ('HEAL', 'Хилы'),
    ('DD', 'ДД'),
    ('MERCHANT', 'Торговцы'),
    ('GUILDMASTER', 'Гилдмастеры'),
    ('QUESTGIVER', 'Квестгиверы'),
    ('BLACKSMITH', 'Кузнецы'),
    ('TANNER', 'Кожевники'),
    ('POTION_MAKER', 'Зельевары'),
    ('SPELL_MASTER', 'Мастера заклинаний'),
]

class Post(models.Model):
    author = models.ForeignKey(User, on_delete=models.CASCADE, related_name='posts')
    title = models.CharField(max_length=200)
    content = models.TextField()
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse('post_detail', args=[str(self.id)])


class Response(models.Model):
    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name='responses')
    author = models.ForeignKey(User, on_delete=models.CASCADE, related_name='responses')
    text = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    accepted = models.BooleanField(default=False)

    def __str__(self):
        return f'Response by {self.author.username} to {self.post.title}'


class OneTimeCode(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    code = models.CharField(max_length=6)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'Code for {self.user.email}'

# Create your models here.
