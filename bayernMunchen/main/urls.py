from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('players/', views.players_list, name='players'),
    path('players/<int:pk>/', views.player_detail, name='player_detail'),
    path('history/', views.history, name='history'),
    path('trophies/', views.trophies, name='trophies'),
]
