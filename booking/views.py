from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db import IntegrityError, transaction
from django.shortcuts import render, redirect, get_object_or_404
from django.views.decorators.http import require_POST
from playbill.models import Performance
from .models import Booking
from .forms import BookingForm
@login_required
def create(request, pk):
    show = get_object_or_404(Performance.objects.select_related('play'), pk=pk)
    form = BookingForm(request.POST or None, performance=show)
    if request.method == 'POST' and form.is_valid():
        try:
            with transaction.atomic():
                booking = form.save(commit=False)
                booking.user, booking.performance, booking.price = request.user, show, show.price
                booking.save()
        except IntegrityError:
            form.add_error(None, 'Место только что забронировали. Выберите другое.')
        else:
            messages.success(request, 'Место забронировано. Оплатите билет в кассе не позднее чем за 30 минут до начала.')
            return redirect('accounts:profile')
    occupied = set(show.bookings.values_list('row', 'seat'))
    seat_rows = [[{'row': r, 'seat': s, 'busy': (r,s) in occupied} for s in range(1,show.seats_per_row+1)] for r in range(1,show.rows+1)]
    return render(request, 'booking.html', {'form': form, 'show': show, 'seat_rows': seat_rows})
@require_POST
@login_required
def cancel(request, code):
    booking = get_object_or_404(Booking, code=code, user=request.user)
    from django.utils import timezone
    if booking.performance.starts_at <= timezone.now():
        messages.error(request, 'Нельзя отменить бронь после начала спектакля.')
    else:
        booking.delete()
        messages.success(request, 'Бронь отменена. Место снова доступно.')
    return redirect('accounts:profile')
