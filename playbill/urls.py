from django.urls import path
from . import views
app_name = 'playbill'
urlpatterns = [path('', views.afisha, name='list'), path('play/<int:pk>/', views.detail, name='detail'), path('troupe/', views.troupe, name='troupe')]
