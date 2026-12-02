from django.urls import path
from .views import quiz
app_name = 'games'
urlpatterns = [path('', quiz, name='quiz')]
