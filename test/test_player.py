import pytest
from player import Player

def test_player_inherits_entity():
    player = Player("Player", 100)
    assert player.name == "Player"
    assert player.hp == 100
    assert hasattr(player, "choose_action")

def test_player_choose_action(monkeypatch):
    player = Player("Player", 100)
    actions = ["attack", "defend", "heal"]

    # Simulate user choosing option 2 (defend)
    monkeypatch.setattr("builtins.input", lambda _: "2")
    choice = player.choose_action(actions)
    assert choice == "defend"
