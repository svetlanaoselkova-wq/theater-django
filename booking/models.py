import uuid
from django.conf import settings
from django.db import models
class Booking(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT, related_name='bookings', verbose_name='Зритель')
    performance = models.ForeignKey('playbill.Performance', on_delete=models.PROTECT, related_name='bookings', verbose_name='Показ')
    row = models.PositiveIntegerField('Ряд')
    seat = models.PositiveIntegerField('Место')
    price = models.DecimalField('Стоимость', max_digits=8, decimal_places=2)
    code = models.UUIDField('Номер брони', default=uuid.uuid4, unique=True, editable=False)
    created_at = models.DateTimeField('Дата бронирования', auto_now_add=True)
    class Meta:
        ordering = ['-created_at']
        constraints = [models.UniqueConstraint(fields=['performance', 'row', 'seat'], name='unique_theater_seat'), models.CheckConstraint(condition=models.Q(row__gte=1, seat__gte=1, price__gt=0), name='positive_booking_values')]
        verbose_name = 'Бронь'
        verbose_name_plural = 'Бронирования'
    def __str__(self): return str(self.code)
