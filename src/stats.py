class Stats:
    """
    Stores the combat attributes of an entity.

    Attributes:
        attack (int): Base attack damage.
        heal (int): Amount of healing when using heal action.
        defense (int): Damage reduction when defending.
    """
    def __init__(self, attack: int = 10, heal: int = 10, defense: int = 5):
        self.attack = attack
        self.heal = heal
        self.defense = defense
