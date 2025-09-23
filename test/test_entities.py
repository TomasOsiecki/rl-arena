import pytest
from src.entities import Entity, Player, Enemy, Stats
from src.enemy_strategy import RandomStrategy

# ------------------------------
# Fixtures
# ------------------------------


@pytest.fixture
def mock_stats():
    """Fixture that provides Stats with predefined values."""
    return Stats(attack=10, heal=15, defense=5)


@pytest.fixture
def base_entity(mock_stats):
    """Fixture for a basic Entity."""
    return Entity("BaseEntity", max_hp=50, stats=mock_stats)


@pytest.fixture
def player(mock_stats):
    """Fixture for a Player."""
    return Player("Hero", max_hp=100, stats=mock_stats)


@pytest.fixture
def enemy(mock_stats):
    """Fixture for an Enemy with a RandomStrategy."""
    strategy = RandomStrategy()
    return Enemy("Goblin", max_hp=80, stats=mock_stats, strategy=strategy)

# ------------------------------
# Tests for Entity
# ------------------------------


def test_entity_take_damage(base_entity):
    base_entity.take_damage(20)
    assert base_entity.hp == 30


def test_entity_heal(base_entity):
    base_entity.hp = 20
    base_entity.heal(15)
    assert base_entity.hp == 35


def test_entity_heal_max_hp(base_entity):
    base_entity.hp = 40
    base_entity.heal(20)
    assert base_entity.hp == 50  # Cannot exceed max_hp


def test_entity_activate_defense(base_entity):
    base_entity.activate_defense()
    assert base_entity.defending is True

# ------------------------------
# Tests for Player
# ------------------------------


def test_player_inherits_entity(player):
    assert player.name == "Hero"
    assert player.hp == 100
    assert isinstance(player.stats, Stats)

# ------------------------------
# Tests for Enemy
# ------------------------------


def test_enemy_inherits_entity(enemy):
    assert enemy.name == "Goblin"
    assert enemy.hp == 80
    assert isinstance(enemy.stats, Stats)
    assert enemy.strategy is not None


def test_enemy_choose_action(enemy):
    actions = ["attack", "heal", "defend"]
    action = enemy.choose_action(actions)
    assert action in actions
