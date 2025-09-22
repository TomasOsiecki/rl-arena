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

    def play_turn(self):
        """
        Execute a full turn: player acts, then enemy acts.
        """
        print("\n--- New Turn ---")
        # Player chooses action
        player_action = self.player.choose_action(self.actions)
        self.resolve_action(self.player, player_action, self.enemy)

        # Check if enemy defeated
        if self.enemy.hp <= 0:
            return

        # Enemy chooses action
        enemy_action = self.enemy.choose_action(self.actions)
        print(f"{self.enemy.name} chooses to {enemy_action}")
        self.resolve_action(self.enemy, enemy_action, self.player)
