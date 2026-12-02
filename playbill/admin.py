from django.contrib import admin
from .models import Play, Actor, Performance
@admin.register(Play)
class PlayAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'genre', 'age')
    search_fields = ('title', 'author')
    filter_horizontal = ('actors',)
@admin.register(Performance)
class PerformanceAdmin(admin.ModelAdmin):
    list_display = ('play', 'starts_at', 'stage', 'price')
    list_filter = ('stage', 'starts_at')
admin.site.register(Actor)
