from entities import Player, Enemy


class Turn:
    """
    Responsibility:
        Handles the logic of a single turn in the game. It coordinates the actions of both
        the player and the enemy within that turn, applying their chosen actions to the
        corresponding targets.

    Key Methods:
        - play(): Executes a full turn: player acts first, then enemy acts (if still alive).
        - resolve_action(actor, action, target): Applies the effect of the chosen action
        (attack, heal, defend) from the actor to the target.

    Usage:
        A Turn instance is created by the Game class for each turn in the game loop.
    """
    def __init__(self, player: Player, enemy: Enemy, actions: list):
        """
        Handles a single turn of the game.

        Args:
            player: Player instance.
            enemy: Enemy instance.
            actions: List of available actions.
        """
        self.player = player
        self.enemy = enemy
        self.actions = actions

    def resolve_action(self, actor, action, target):
        """
        Apply the chosen action from actor to target.

        Args:
            actor: Entity performing the action.
            action: str, one of "attack", "defend", "heal".
            target: Entity being affected (if applicable).
        """
        if action == "attack":
            damage = 10
            target.take_damage(damage)
        elif action == "heal":
            heal_amount = 10
            actor.heal(heal_amount)
        elif action == "defend":
            actor.activate_defense()
        else:
            print(f"Unknown action: {action}")

    def play(self):
        """
        Execute a full turn where both player and enemy choose actions,
        and effects are applied simultaneously, taking into account their stats.
        """
        print("\n--- New Turn ---")

        # 1️⃣ Both choose actions
        player_action = self.player.choose_action(self.actions)
        enemy_action = self.enemy.choose_action(self.actions)
        print(f"{self.enemy.name} chooses to {enemy_action}")

        # 2️⃣ Activate defense first (reduce incoming damage)
        if player_action == "defend":
            self.player.activate_defense()
            print(f"{self.player.name} is defending this turn!")
        if enemy_action == "defend":
            self.enemy.activate_defense()
            print(f"{self.enemy.name} is defending this turn!")

        # 3️⃣ Apply attacks and healing immediately using Stats
        # Player's action
        if player_action == "attack":
            self.enemy.take_damage(self.player.stats.attack)
            print(f"{self.player.name} attacks {self.enemy.name} for {self.player.stats.attack} damage!")
        elif player_action == "heal":
            self.player.heal(self.player.stats.heal)
            print(f"{self.player.name} heals for {self.player.stats.heal} HP!")

        # Enemy's action
        if enemy_action == "attack":
            self.player.take_damage(self.enemy.stats.attack)
            print(f"{self.enemy.name} attacks {self.player.name} for {self.enemy.stats.attack} damage!")
        elif enemy_action == "heal":
            self.enemy.heal(self.enemy.stats.heal)
            print(f"{self.enemy.name} heals for {self.enemy.stats.heal} HP!")

        # 4️⃣ Show current HP
        print(f"{self.player.name}: {self.player.hp}/{self.player.max_hp} HP")
        print(f"{self.enemy.name}: {self.enemy.hp}/{self.enemy.max_hp} HP")
