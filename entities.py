# entities.py
from stats import Stats


class Entity:
    def __init__(self, name: str, max_hp: int, stats: Stats = Stats()):
        """
        Base class for all game entities (Player, Enemy, etc.).

        Args:
            name (str): The name of the entity.
            max_hp (int): The maximum health points of the entity.
        """
        self.name = name
        self.max_hp = max_hp
        self.hp = max_hp
        self.defending = False
        self.stats = stats

    def take_damage(self, amount: int):
        """
        Apply damage to the entity. If defending, damage is reduced by half.

        Args:
            amount (int): The amount of damage to apply.
        """
        if self.defending:
            amount = amount - self.stats.defense  # Defense reduces damage by half
            self.defending = False  # Defense lasts only one turn
        self.hp = self.hp - amount
        print(f"{self.name} takes {amount} damage. HP: {self.hp}/{self.max_hp}")

    def heal(self, amount: int):
        """
        Heal the entity, without exceeding max HP.

        Args:
            amount (int): The amount of health to restore.
        """
        self.hp = min(self.max_hp, self.hp + amount)
        print(f"{self.name} heals {amount}. HP: {self.hp}/{self.max_hp}")

    def activate_defense(self):
        """
        Set the entity in defending mode for one turn.
        """
        self.defending = True
        print(f"{self.name} is defending.")


class Player(Entity):
    def __init__(self, name: str, max_hp: int, stats: Stats):
        """
        Player entity controlled by human input.

        Args:
            name (str): Player name.
            max_hp (int): Maximum health points.
        """
        super().__init__(name, max_hp, stats)

    def choose_action(self, actions: list[str]) -> str:
        """
        Ask the player to choose an action via console input.

        Args:
            actions (list[str]): Available actions.

        Returns:
            str: The chosen action.
        """
        print("\nAvailable actions:")
        for i, action in enumerate(actions, 1):
            print(f"{i}. {action}")

        while True:
            try:
                choice = int(input("Select an action: "))
                if 1 <= choice <= len(actions):
                    return actions[choice - 1]
            except ValueError:
                pass
            print("Invalid choice. Try again.")


class Enemy(Entity):
    def __init__(self, name: str, max_hp: int, strategy, stats: Stats):
        """
        Enemy entity controlled by a strategy.

        Args:
            name (str): Enemy name.
            max_hp (int): Maximum health points.
            strategy (EnemyStrategy): Strategy object controlling the enemy.
        """
        super().__init__(name, max_hp, stats=stats)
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
