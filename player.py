# player.py
from entities import Entity

class Player(Entity):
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
