import pytest
from src.entities import Player, Enemy, Stats
from src.enemy_strategy import RandomStrategy
from src.game import Game

# ------------------------------
# Fixtures
# ------------------------------


@pytest.fixture
def mock_stats():
    """
    Stats para pruebas de Game, ajustados para que la partida termine rápidamente.
    """
    return Stats(attack=15, heal=5, defense=0)


@pytest.fixture
def player(mock_stats):
    """Player con HP bajo para terminar rápido la partida"""
    return Player("Hero", max_hp=30, stats=mock_stats)


@pytest.fixture
def enemy(mock_stats):
    """Enemy con HP bajo y RandomStrategy"""
    strategy = RandomStrategy()
    return Enemy("Goblin", max_hp=30, stats=mock_stats, strategy=strategy)


@pytest.fixture
def actions():
    return ["attack", "heal", "defend"]

# ------------------------------
# Helpers para forzar acciones
# ------------------------------


@pytest.fixture
def force_player_action(monkeypatch):
    """
    Fixture para forzar la acción del player.
    Devuelve una función para setear la acción deseada.
    """
    def _force(player, action):
        monkeypatch.setattr(player, "choose_action", lambda actions: action)
    return _force


@pytest.fixture
def force_enemy_action(monkeypatch):
    """
    Fixture para forzar la acción del enemy.
    Devuelve una función para setear la acción deseada.
    """
    def _force(enemy, action):
        monkeypatch.setattr(enemy, "choose_action", lambda actions: action)
    return _force

# ------------------------------
# Tests de Game
# ------------------------------


def test_game_run_player_wins(player, enemy, force_player_action, force_enemy_action):
    """
    Simula un juego donde el player siempre ataca y el enemy siempre cura.
    El player debería ganar después de unos pocos turnos.
    """
    force_player_action(player, "attack")
    force_enemy_action(enemy, "heal")

    game = Game(player, enemy)

    while not game.is_over():
        game.play_single_turn()

    assert enemy.hp <= 0
    assert player.hp > 0


def test_game_run_enemy_wins(player, enemy, force_player_action, force_enemy_action):
    """
    Simula un juego donde el player siempre cura y el enemy siempre ataca.
    El enemy debería ganar después de unos pocos turnos.
    """
    force_player_action(player, "heal")
    force_enemy_action(enemy, "attack")

    game = Game(player, enemy)

    while not game.is_over():
        game.play_single_turn()

    assert player.hp <= 0
    assert enemy.hp > 0
