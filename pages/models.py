from django.db import models
class Message(models.Model):
    name = models.CharField('Имя', max_length=100)
    email = models.EmailField('Почта')
    text = models.TextField('Сообщение')
    created_at = models.DateTimeField(auto_now_add=True)
    class Meta:
        verbose_name = 'Обращение'
        verbose_name_plural = 'Обращения'
    def __str__(self): return self.name
