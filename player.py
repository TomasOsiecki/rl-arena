# player.py
from entities import Entity

# enemy.py
from entities import Entity

class Enemy(Entity):
    def __init__(self, name: str, max_hp: int, strategy):
        """
        Enemy entity controlled by a strategy.
        
        Args:
            name (str): Enemy name.
            max_hp (int): Maximum health points.
            strategy (EnemyStrategy): Strategy object controlling the enemy.
        """
        super().__init__(name, max_hp)
        self.strategy = strategy

    def choose_action(self, actions: list[str]) -> str:
        """
        Delegate action choice to the strategy.
        
        Args:
            actions (list[str]): Available actions.
        
        Returns:
            str: The chosen action.
        """
        return self.strategy.choose_action(self, actions)
