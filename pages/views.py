from django.shortcuts import render, redirect
from django.contrib import messages
from django.utils import timezone
from playbill.models import Performance
from .models import Message
from .forms import ContactForm
def home(request):
    return render(request, 'home.html', {'shows': Performance.objects.filter(starts_at__gt=timezone.now()).select_related('play')[:3]})
def about(request): return render(request, 'about.html')
def contacts(request):
    form = ContactForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        Message.objects.create(**form.cleaned_data)
        messages.success(request, 'Спасибо! Ваше обращение сохранено.')
        return redirect('pages:home')
    return render(request, 'form.html', {'form': form, 'title': 'На связи с театром', 'subtitle': 'Учебный театр «Антракт» · Тула. Напишите нам через форму.', 'button': 'Отправить сообщение'})
