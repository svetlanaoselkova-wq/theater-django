from datetime import timedelta
from decimal import Decimal
from django.test import TestCase, Client
from django.urls import reverse
from django.utils import timezone
from django.db import IntegrityError, transaction
from django.core.management import call_command
from accounts.models import User
from pages.models import Message
from playbill.models import Play, Performance
from .models import Booking

class TheaterTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.user = User.objects.create_user('viewer', 'viewer@example.test', 'Test-Pass-2468')
        cls.other = User.objects.create_user('other', 'other@example.test', 'Test-Pass-2468')
        cls.play = Play.objects.create(title='Тестовый спектакль', author='Автор', director='Режиссёр', genre='Драма', description='Описание', duration=120)
        cls.show = Performance.objects.create(play=cls.play, starts_at=timezone.now()+timedelta(days=3), price=Decimal('900.00'))
    def setUp(self): self.client.force_login(self.user)
    def book(self, **kwargs):
        data = {'user':self.user,'performance':self.show,'row':1,'seat':1,'price':self.show.price}
        data.update(kwargs)
        return Booking.objects.create(**data)
    def test_public_pages_and_404(self):
        for url in ['/', '/afisha/', '/afisha/troupe/', '/about/', '/contacts/', '/games/', '/auth/login/', '/accounts/register/', f'/afisha/play/{self.play.pk}/']:
            self.assertEqual(self.client.get(url).status_code, 200, url)
        self.assertEqual(self.client.get('/afisha/play/99999/').status_code,404)
    def test_filters(self):
        self.assertContains(self.client.get('/afisha/?genre=Драма'),self.play.title)
        self.assertNotContains(self.client.get('/afisha/?genre=Комедия'),self.play.title)
        self.assertEqual(self.client.get('/afisha/?date=wrong').status_code,200)
    def test_booking_and_server_price(self):
        r=self.client.post(reverse('booking:create',args=[self.show.pk]),{'row':1,'seat':1,'price':'1'})
        self.assertRedirects(r,reverse('accounts:profile'))
        self.assertEqual(Booking.objects.get().price,Decimal('900.00'))
    def test_double_booking_rejected(self):
        self.book()
        response=self.client.post(reverse('booking:create',args=[self.show.pk]),{'row':1,'seat':1})
        self.assertContains(response,'Это место уже занято')
        self.assertEqual(Booking.objects.count(),1)
        with self.assertRaises(IntegrityError):
            with transaction.atomic(): self.book(user=self.other)
    def test_out_of_range(self):
        for row,seat in [(0,1),(99,1),(1,99),(-1,1)]:
            self.client.post(reverse('booking:create',args=[self.show.pk]),{'row':row,'seat':seat})
        self.assertEqual(Booking.objects.count(),0)
    def test_past_show(self):
        self.show.starts_at=timezone.now()-timedelta(hours=1); self.show.save()
        self.client.post(reverse('booking:create',args=[self.show.pk]),{'row':1,'seat':1})
        self.assertFalse(Booking.objects.exists())
    def test_cancel_owner_only_and_post(self):
        b=self.book(); url=reverse('booking:cancel',args=[b.code])
        self.assertEqual(self.client.get(url).status_code,405)
        self.client.force_login(self.other)
        self.assertEqual(self.client.post(url).status_code,404)
        self.assertNotContains(self.client.get(reverse('accounts:profile')),str(b.code))
        self.client.force_login(self.user); self.client.post(url)
        self.assertFalse(Booking.objects.exists())
    def test_auth_required(self):
        self.client.logout()
        self.assertEqual(self.client.get(reverse('booking:create',args=[self.show.pk])).status_code,302)
    def test_csrf(self):
        c=Client(enforce_csrf_checks=True); c.force_login(self.user)
        self.assertEqual(c.post(reverse('booking:create',args=[self.show.pk]),{'row':1,'seat':1}).status_code,403)
    def test_contacts(self):
        self.client.post('/contacts/',{'name':'Зритель','email':'test@example.test','text':'Вопрос о спектакле'})
        self.assertEqual(Message.objects.count(),1)
        self.client.post('/contacts/',{'name':'Зритель','email':'bad','text':'Текст'})
        self.assertEqual(Message.objects.count(),1)
    def test_register(self):
        self.client.logout()
        r=self.client.post('/accounts/register/',{'username':'newviewer','email':'new@example.test','password1':'Theater-Pass-7654','password2':'Theater-Pass-7654','agree':'on'})
        self.assertEqual(r.status_code,302)
        self.assertTrue(User.objects.filter(username='newviewer').exists())
    def test_quiz(self):
        from games.guess_author import check_answer
        self.assertTrue(check_answer(' ЧЕХОВ ','Чехов'))
        self.assertFalse(check_answer('Гоголь','Чехов'))
        self.client.get('/games/')
        from games.guess_author import QUESTIONS
        idx=self.client.session['quiz_idx']
        self.assertContains(self.client.post('/games/',{'answer':QUESTIONS[idx][1]}),'Верно!')
    def test_seed_repeatable(self):
        call_command('load_theater_data',verbosity=0)
        counts=(Play.objects.count(),Performance.objects.count())
        call_command('load_theater_data',verbosity=0)
        self.assertEqual(counts,(Play.objects.count(),Performance.objects.count()))
    def test_password_reset_and_change_pages(self):
        for url in ['/auth/password_change/','/auth/password_reset/','/auth/reset/done/']:
            self.assertEqual(self.client.get(url).status_code,200)
