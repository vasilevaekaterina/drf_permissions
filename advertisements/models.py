from django.conf import settings
from django.db import models
from django.forms import ValidationError


class AdvertisementStatusChoices(models.TextChoices):
    """Статусы объявления."""

    OPEN = "OPEN", "Открыто"
    CLOSED = "CLOSED", "Закрыто"
    DRAFT = "DRAFT", "Черновик"


class Advertisement(models.Model):
    """Объявление."""

    title = models.TextField()
    description = models.TextField(default='')
    status = models.TextField(
        choices=AdvertisementStatusChoices.choices,
        default=AdvertisementStatusChoices.OPEN
    )
    creator = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
    )
    created_at = models.DateTimeField(
        auto_now_add=True
    )
    updated_at = models.DateTimeField(
        auto_now=True
    )

    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Объявление'
        verbose_name_plural = 'Объявления'

    def __str__(self):
        return self.title

    def clean(self):
        """Валидация"""
        if (self.status == AdvertisementStatusChoices.OPEN and
            self.pk is None and
            Advertisement.objects.filter(
                creator=self.creator,
                status=AdvertisementStatusChoices.OPEN
                ).count() >= 10):
            raise ValidationError('Не больше 10 открытых объявлений')


class FavoriteAdvertisement(models.Model):
    """Избранные"""
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        verbose_name='Пользователь'
    )
    advertisement = models.ForeignKey(
        Advertisement,
        on_delete=models.CASCADE,
        verbose_name='Объявления'
    )
    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name='Дата добавления'
    )

    class Meta:
        verbose_name = 'Избранное объявление'
        verbose_name_plural = 'Избранные объявления'
        unique_together = ['user', 'advertisement']

    def __str__(self):
        return f'{self.user.username} - {self.advertisement.title}'

    def clean(self):
        if self.advertisement.creator == self.user:
            raise ValidationError(
                'Нельзя добавлять свои объявления в Избранное'
                )
