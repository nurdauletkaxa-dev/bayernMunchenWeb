from django.contrib import admin
from .models import Player, Trophy, HistoryEvent

@admin.register(Player)
class PlayerAdmin(admin.ModelAdmin):
    list_display = ("name", "number", "position", "active")
    list_filter = ("position", "active", "nationality")
    search_fields = ("name",)

@admin.register(Trophy)
class TrophyAdmin(admin.ModelAdmin):
    list_display = ("name", "year")
    search_fields = ("name",)

@admin.register(HistoryEvent)
class HistoryEventAdmin(admin.ModelAdmin):
    list_display = ("year", "title")
    search_fields = ("title", "year")
