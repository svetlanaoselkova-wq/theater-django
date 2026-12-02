from datetime import timedelta
from decimal import Decimal
from django.core.management.base import BaseCommand
from django.utils import timezone
from playbill.models import Play, Actor, Performance
class Command(BaseCommand):
    help = 'Загрузить демонстрационный репертуар без удаления существующих данных'
    def handle(self, *args, **options):
        actors = []
        for name, role, bio in [('Анна Лебедева', 'Актриса', 'В учебном репертуаре исполняет лирические и драматические роли.'), ('Михаил Орлов', 'Актёр', 'В учебных постановках соединяет характерные роли и психологическую драму.'), ('Елена Соколова', 'Актриса', 'Работает над классическими образами и современной сценической речью.')]:
            actor, _ = Actor.objects.get_or_create(name=name, defaults={'role': role, 'biography': bio})
            actors.append(actor)
        data = [('Вишнёвый сад', 'А. П. Чехов', 'Драма', 'cherry', 150, 12, 900, 'История о доме, памяти и переменах. Герои прощаются с привычным миром, пока сад продолжает цвести.'), ('Ревизор', 'Н. В. Гоголь', 'Комедия', 'revizor', 130, 12, 750, 'Одна ошибка превращает тихий город в сцену большого переполоха. Смешная и тревожная история о страхе разоблачения.'), ('Гроза', 'А. Н. Островский', 'Драма', 'groza', 140, 16, 850, 'Катерина ищет свободу в мире строгих правил. Спектакль о выборе, любви и праве услышать собственный голос.'), ('Гамлет', 'У. Шекспир', 'Трагедия', 'hamlet', 170, 16, 1100, 'Молодой принц пытается разобраться в мире, где правда скрыта за ролью. Знакомый вопрос звучит с новой силой.')]
        for i, (title,author,genre,poster,duration,age,price,description) in enumerate(data):
            play, _ = Play.objects.get_or_create(title=title, defaults={'author':author,'genre':genre,'poster':f'posters/{poster}.svg','duration':duration,'age':age,'description':description,'director':'Постановочная группа «Антракт»'})
            play.actors.set(actors[:2] if i % 2 else actors[1:])
            if not play.performances.filter(starts_at__gt=timezone.now()).exists():
                for j in range(3):
                    dt = (timezone.localtime()+timedelta(days=2+i*2+j*8)).replace(hour=19 if i != 1 else 18, minute=0,second=0,microsecond=0)
                    Performance.objects.get_or_create(play=play, starts_at=dt, defaults={'price':Decimal(price), 'stage':'Камерная сцена' if i == 1 else 'Большая сцена'})
        self.stdout.write(self.style.SUCCESS('Репертуар театра загружен.'))
