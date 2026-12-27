from django.contrib.auth.models import AbstractUser
from django.db import models

from django.core.validators import RegexValidator


MAX_EMAIL_LENGTH = 254
MAX_NAME_LENGTH = 150


class User(AbstractUser):
    email = models.EmailField(
        'адрес электронной почты',
        max_length=MAX_EMAIL_LENGTH,
        unique=True,
    )
    username = models.CharField(
        'уникальный юзернейм',
        max_length=MAX_NAME_LENGTH,
        unique=True,
        validators=[
            RegexValidator(
                regex=r'^[\w.@+-]+\Z',
                message='Недопустимые символы в username.'
            )
        ],
    )
    first_name = models.CharField(
        'имя',
        max_length=MAX_NAME_LENGTH,
    )
    last_name = models.CharField(
        'фамилия',
        max_length=MAX_NAME_LENGTH,
    )
    avatar = models.ImageField(
        'аватар',
        upload_to='users/avatars/',
        blank=True,
        null=True,
    )

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ('username', 'first_name', 'last_name')

    class Meta:
        verbose_name = 'пользователь'
        verbose_name_plural = 'пользователи'
        ordering = ('username',)

    def __str__(self):
        return self.username


class Subscribe(models.Model):
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='subscriptions',
        verbose_name='подписчик',
    )
    author = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='subscribers',
        verbose_name='автор',
    )

    class Meta:
        verbose_name = 'подписка'
        verbose_name_plural = 'подписки'
        constraints = (
            models.UniqueConstraint(
                fields=('user', 'author'),
                name='unique_subscribe',
            ),
        )

    def __str__(self):
        return f'{self.user} подписан на {self.author}'
