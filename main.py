from game import Game
from entities import Player, Enemy
from enemy_strategy import RandomStrategy


def main():
    # Create player
    player_name = input("Enter your player name: ")
    player = Player(player_name, max_hp=100)

    # Create enemy with a strategy
    enemy_name = "Goblin"
    # Choose a strategy: RandomStrategy() or SimpleHeuristicStrategy()
    enemy_strategy = RandomStrategy()
    enemy = Enemy(enemy_name, max_hp=100, strategy=enemy_strategy)

    # Create and run the game
    game = Game(player, enemy)
    game.run()

if __name__ == "__main__":
    main()
