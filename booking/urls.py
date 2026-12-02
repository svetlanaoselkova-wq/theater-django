from django.urls import path
from . import views
app_name = 'booking'
urlpatterns = [path('<int:pk>/', views.create, name='create'), path('cancel/<uuid:code>/', views.cancel, name='cancel')]
