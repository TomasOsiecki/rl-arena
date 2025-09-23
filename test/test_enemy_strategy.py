import pytest
from src.entities import Entity
from src.enemy_strategy import RandomStrategy, SimpleHeuristicStrategy


def test_random_strategy(monkeypatch):
    enemy = Entity("Goblin", 100)
    actions = ["attack", "defend", "heal"]

    # Force random.choice to return "heal"
    monkeypatch.setattr("random.choice", lambda _: "heal")
    strategy = RandomStrategy()
    choice = strategy.choose_action(enemy, actions)
    assert choice == "heal"


def test_simple_heuristic_strategy_attack():
    enemy = Entity("Goblin", 100)
    enemy.hp = 80  # Above 30% HP
    actions = ["attack", "heal"]
    strategy = SimpleHeuristicStrategy()
    choice = strategy.choose_action(enemy, actions)
    assert choice == "attack"


def test_simple_heuristic_strategy_heal():
    enemy = Entity("Goblin", 100)
    enemy.hp = 20  # Below 30% HP
    actions = ["attack", "heal"]
    strategy = SimpleHeuristicStrategy()
    choice = strategy.choose_action(enemy, actions)
    assert choice == "heal"
