# enemy_strategy.py
import random
from abc import ABC, abstractmethod
from entities import Entity

class EnemyStrategy(ABC):
    @abstractmethod
    def choose_action(self, enemy: Entity, actions: list[str]) -> str:
        """
        Decide the enemy's action.
        
        Args:
            enemy (Entity): The enemy entity itself.
            actions (list[str]): Available actions.
        
        Returns:
            str: The chosen action.
        """
        pass


class RandomStrategy(EnemyStrategy):
    def choose_action(self, enemy: Entity, actions: list[str]) -> str:
        return random.choice(actions)


class SimpleHeuristicStrategy(EnemyStrategy):
    def choose_action(self, enemy: Entity, actions: list[str]) -> str:
        # Example heuristic: heal if HP < 30% of max, otherwise attack
        if enemy.hp < enemy.max_hp * 0.3 and "heal" in actions:
            return "heal"
        elif "attack" in actions:
            return "attack"
        return random.choice(actions)
