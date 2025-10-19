from django.shortcuts import render, get_object_or_404
from .models import Player, Trophy, HistoryEvent

# Главная страница
def home(request):
    return render(request, 'main/home.html')

# Список игроков
def players_list(request):
    players = Player.objects.all()
    return render(request, 'main/players.html', {'players': players})

# Детали игрока
def player_detail(request, pk):
    player = get_object_or_404(Player, pk=pk)
    return render(request, 'main/player_detail.html', {'player': player})

# Список трофеев
def trophies(request):
    trophies = Trophy.objects.all()
    return render(request, 'main/trophies.html', {'trophies': trophies})

# История клуба
def history(request):
    events = HistoryEvent.objects.all()
    return render(request, 'main/history.html', {'events': events})
