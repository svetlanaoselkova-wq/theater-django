from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator
class Actor(models.Model):
    name = models.CharField('Имя', max_length=120)
    role = models.CharField('Амплуа', max_length=120)
    biography = models.TextField('Биография')
    class Meta:
        verbose_name = 'Артист'
        verbose_name_plural = 'Труппа'
    def __str__(self): return self.name
class Play(models.Model):
    title = models.CharField('Название', max_length=160)
    author = models.CharField('Автор', max_length=120)
    director = models.CharField('Режиссёр', max_length=120)
    genre = models.CharField('Жанр', max_length=80)
    description = models.TextField('Описание')
    duration = models.PositiveIntegerField('Продолжительность в минутах')
    age = models.PositiveIntegerField('Возраст', default=12)
    poster = models.CharField('Афиша', max_length=120, default='posters/cherry.svg')
    actors = models.ManyToManyField(Actor, related_name='plays', verbose_name='Актёры')
    class Meta:
        verbose_name = 'Спектакль'
        verbose_name_plural = 'Спектакли'
    def __str__(self): return self.title
class Performance(models.Model):
    play = models.ForeignKey(Play, on_delete=models.PROTECT, related_name='performances', verbose_name='Спектакль')
    starts_at = models.DateTimeField('Начало')
    stage = models.CharField('Сцена', max_length=80, default='Большая сцена')
    price = models.DecimalField('Цена билета', max_digits=8, decimal_places=2, validators=[MinValueValidator(1)])
    rows = models.PositiveIntegerField('Рядов', default=6, validators=[MinValueValidator(1), MaxValueValidator(30)])
    seats_per_row = models.PositiveIntegerField('Мест в ряду', default=10, validators=[MinValueValidator(1), MaxValueValidator(40)])
    class Meta:
        ordering = ['starts_at']
        verbose_name = 'Показ'
        verbose_name_plural = 'Показы'
    def __str__(self): return f'{self.play} — {self.starts_at:%d.%m.%Y %H:%M}'
