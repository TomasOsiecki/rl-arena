# entities.py

class Entity:
    def __init__(self, name: str, max_hp: int):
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

    def take_damage(self, amount: int):
        """
        Apply damage to the entity. If defending, damage is reduced by half.
        
        Args:
            amount (int): The amount of damage to apply.
        """
        if self.defending:
            amount = amount // 2  # Defense reduces damage by half
            self.defending = False  # Defense lasts only one turn
        self.hp = max(0, self.hp - amount)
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
