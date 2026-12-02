from datetime import date
from django.shortcuts import render, get_object_or_404
from django.utils import timezone
from .models import Play, Actor, Performance
def afisha(request):
    shows = Performance.objects.filter(starts_at__gt=timezone.now()).select_related('play')
    genre = request.GET.get('genre', '')
    day = request.GET.get('date', '')
    if genre: shows = shows.filter(play__genre=genre)
    if day:
        try: shows = shows.filter(starts_at__date=date.fromisoformat(day))
        except ValueError: day = ''
    return render(request, 'afisha.html', {'shows': shows, 'genres': Play.objects.values_list('genre', flat=True).distinct(), 'genre': genre, 'day': day})
def detail(request, pk):
    play = get_object_or_404(Play.objects.prefetch_related('actors'), pk=pk)
    return render(request, 'detail.html', {'play': play, 'shows': play.performances.filter(starts_at__gt=timezone.now())})
def troupe(request): return render(request, 'troupe.html', {'actors': Actor.objects.all()})
