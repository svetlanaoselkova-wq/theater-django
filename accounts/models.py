from django.contrib.auth.models import AbstractUser
from django.db import models
class User(AbstractUser):
    email = models.EmailField('Электронная почта', unique=True)
    phone = models.CharField('Телефон', max_length=30, blank=True)
    class Meta:
        verbose_name = 'Зритель'
        verbose_name_plural = 'Зрители'
