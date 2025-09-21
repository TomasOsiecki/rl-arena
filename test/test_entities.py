import pytest
from entities import Entity

def test_entity_take_damage():
    entity = Entity("Hero", 100)
    entity.take_damage(30)
    assert entity.hp == 70

def test_entity_defense_reduces_damage():
    entity = Entity("Hero", 100)
    entity.activate_defense()
    entity.take_damage(30)
    assert entity.hp == 85  # Damage reduced to 15

def test_entity_heal():
    entity = Entity("Hero", 100)
    entity.take_damage(50)
    entity.heal(20)
    assert entity.hp == 70

def test_entity_cannot_exceed_max_hp():
    entity = Entity("Hero", 100)
    entity.heal(20)
    assert entity.hp == 100  # Cannot go over max HP
