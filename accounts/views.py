from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from .forms import RegisterForm
def register(request):
    form = RegisterForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        login(request, form.save())
        return redirect('accounts:profile')
    return render(request, 'form.html', {'form': form, 'title': 'Стать зрителем', 'subtitle': 'Ваши вечера в театре начинаются здесь.', 'button': 'Создать аккаунт'})
@login_required
def profile(request):
    return render(request, 'profile.html', {'bookings': request.user.bookings.select_related('performance__play')})
