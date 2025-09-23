import pytest
from src.entities import Player, Enemy, Stats
from src.turn import Turn
from src.enemy_strategy import RandomStrategy

# ------------------------------
# Fixtures
# ------------------------------


@pytest.fixture
def mock_stats():
    return Stats(attack=10, heal=15, defense=5)


@pytest.fixture
def player(mock_stats):
    return Player("Hero", max_hp=100, stats=mock_stats)


@pytest.fixture
def enemy(mock_stats):
    strategy = RandomStrategy()
    return Enemy("Goblin", max_hp=80, stats=mock_stats, strategy=strategy)


@pytest.fixture
def actions():
    return ["attack", "heal", "defend"]

# ------------------------------
# Helper to mock player.choose_action
# ------------------------------


@pytest.fixture
def force_player_action(monkeypatch):
    """
    Fixture to force the player to choose a specific action.
    Returns a function to set the action.
    """
    def _force(player, action):
        monkeypatch.setattr(player, "choose_action", lambda actions: action)
    return _force


@pytest.fixture
def force_enemy_action(monkeypatch):
    """
    Fixture to force the enemy to choose a specific action.
    Returns a function to set the action.
    """
    def _force(enemy, action):
        monkeypatch.setattr(enemy, "choose_action", lambda actions: action)
    return _force

# ------------------------------
# Tests for Turn
# ------------------------------


def test_turn_attack_vs_attack(player, enemy, actions, force_player_action, force_enemy_action):
    """
     Test a turn where both player and enemy choose to attack.
    """
    force_player_action(player, "attack")
    force_enemy_action(enemy, "attack")

    turn = Turn(player, enemy, actions)
    turn.play()

    # Both should have taken damage
    assert player.hp == 90  # 100 - enemy attack (10)
    assert enemy.hp == 70   # 80 - player attack (10)


def test_turn_attack_vs_heal(player, enemy, actions, force_player_action, force_enemy_action):
    """
    Test a turn where player attacks and enemy heals.
    """
    force_player_action(player, "attack")
    force_enemy_action(enemy, "heal")

    enemy.hp = 50  # Reduce enemy HP to test healing
    turn = Turn(player, enemy, actions)
    turn.play()

    # Player attacks, enemy heals
    assert player.hp == 100  # No damage to player
    assert enemy.hp == 55    # 50 + 15 heal - 10 damage = 55


def test_turn_defend_vs_attack(player, enemy, actions, force_player_action, force_enemy_action):
    """
    Test a turn where player defends and enemy attacks.
    """
    force_player_action(player, "defend")
    force_enemy_action(enemy, "attack")

    turn = Turn(player, enemy, actions)
    turn.play()

    # Player takes damage (depending on how defense is implemented)
    # For example, if defense reduces damage by 5:
    expected_hp = 100 - enemy.stats.attack + player.stats.defense
    assert player.hp == expected_hp


def test_turn_heal_vs_heal(player, enemy, actions, force_player_action, force_enemy_action):
    """
    Test a turn where both player and enemy choose to heal.
    """
    force_player_action(player, "heal")
    force_enemy_action(enemy, "heal")

    player.hp = 80
    enemy.hp = 60

    turn = Turn(player, enemy, actions)
    turn.play()

    # Both heal
    assert player.hp == 95  # 80 + 15
    assert enemy.hp == 75   # 60 + 15
