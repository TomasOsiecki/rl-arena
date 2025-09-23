# game.py
from src.turn import Turn
from src.entities import Player, Enemy


class Game:
    """
    Responsibility:
        Orchestrates the main loop of the game. It manages the player and enemy entities,
        delegates the execution of individual turns to the Turn class, and checks for
        victory conditions after each turn.

    Key Methods:
        - run(): Starts the game loop and continues until one entity is defeated.
        - play_turn(): Creates a Turn instance and executes a single turn.
        - is_over(): Checks if the game has ended and prints the winner.

    Usage:
        Instantiate with a Player and an Enemy, then call run() to play a complete game.
    """
    def __init__(self, player: Player, enemy: Enemy):
        """
        Main game loop controller.

        Args:
            player: Player instance.
            enemy: Enemy instance.
        """
        self.player = player
        self.enemy = enemy
        self.actions = ["attack", "defend", "heal"]

    def is_over(self):
        """
        Check if the game has ended.
        """
        if self.player.hp <= 0:
            print(f"{self.player.name} has been defeated! {self.enemy.name} wins!")
            return True
        elif self.enemy.hp <= 0:
            print(f"{self.enemy.name} has been defeated! {self.player.name} wins!")
            return True
        return False

    def play_single_turn(self):
        """
        Play a single turn by delegating to Turn class.
        """
        turn = Turn(self.player, self.enemy, self.actions)
        turn.play()

    def run(self):
        """
        Run the game until someone wins.
        """
        print(f"Starting game: {self.player.name} vs {self.enemy.name}")
        while not self.is_over():
            self.play_single_turn()
        print("Game over!")
