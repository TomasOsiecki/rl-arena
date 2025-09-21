import pytest
from enemy import Enemy
from enemy_strategy import RandomStrategy

def test_enemy_inherits_entity():
    enemy = Enemy("Goblin", 50, RandomStrategy())
    assert enemy.name == "Goblin"
    assert enemy.hp == 50
    assert hasattr(enemy, "choose_action")

def test_enemy_uses_strategy(monkeypatch):
    enemy = Enemy("Goblin", 50, RandomStrategy())
    actions = ["attack", "defend", "heal"]

    # Force RandomStrategy to return a fixed value
    monkeypatch.setattr("random.choice", lambda _: "attack")
    choice = enemy.choose_action(actions)
    assert choice == "attack"
