from django.db import models
from django.contrib.auth.models import User
import os

def presentation_upload_to(instance, filename):
    # Функция для генерации уникального имени файла презентации
    ext = filename.split('.')[-1]
    return f'presentations/user_{instance.user.id}_presentation.{ext}'

def description_upload_to(instance, filename):
    ext = filename.split('.')[-1]
    return f'descriptions/user_{instance.user.id}_description.{ext}'

class Application(models.Model):
    PROJECT_TYPE_CHOICES = [
        ('practical', 'практический'),
        ('research', 'исследовательский'),
    ]
    DIRECTION_CHOICES = [
        ('it', 'Информационные технологии'),
        ('bio', 'Биотехнологии'),
        ('robotics', 'Робототехника'),
        ('energy', 'Энергетика'),
        ('materials', 'Науки о материалах'),
    ]

    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name='application',
        verbose_name='Пользователь'
    )
    title = models.CharField('Название проекта', max_length=200)
    project_type = models.CharField('Тип проекта', max_length=20, choices=PROJECT_TYPE_CHOICES)
    direction = models.CharField('Направление', max_length=100, choices=DIRECTION_CHOICES)
    abstract = models.TextField('Аннотация')
    presentation_file = models.FileField(
        'Файл презентации',
        upload_to=presentation_upload_to,
        help_text='Только PDF'
    )
    description_file = models.FileField(
        'Файл описания',
        upload_to=description_upload_to,
        help_text='Только PDF'
    )
    created_at = models.DateTimeField('Дата создания', auto_now_add=True)
    updated_at = models.DateTimeField('Дата изменения', auto_now=True)

    class Meta:
        verbose_name = 'Заявка'
        verbose_name_plural = 'Заявки'

    def __str__(self):
        return f'Заявка {self.user.username}'