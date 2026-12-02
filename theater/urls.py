from django.contrib import admin
from django.urls import path, include
admin.site.site_header = 'Антракт — управление театром'
urlpatterns = [path('admin/', admin.site.urls), path('', include('pages.urls')), path('afisha/', include('playbill.urls')), path('booking/', include('booking.urls')), path('accounts/', include('accounts.urls')), path('auth/', include('django.contrib.auth.urls')), path('games/', include('games.urls'))]
