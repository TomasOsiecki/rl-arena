from src.game import Game
from src.stats import Stats
from src.entities import Player, Enemy
from src.enemy_strategy import SimpleHeuristicStrategy


def main():
    # Crear jugador
    player_name = input("Enter your player name: ")
    player_stats = Stats(attack=12, heal=8, defense=5)  # Stats personalizables
    player = Player(player_name, max_hp=100, stats=player_stats)

    # Crear enemigo con estrategia y stats
    enemy_name = "Goblin"
    enemy_stats = Stats(attack=10, heal=6, defense=4)
    enemy_strategy = SimpleHeuristicStrategy()
    enemy = Enemy(enemy_name, max_hp=100, stats=enemy_stats, strategy=enemy_strategy)

    # Crear y ejecutar el juego
    game = Game(player, enemy)
    game.run()


if __name__ == "__main__":
    main()
