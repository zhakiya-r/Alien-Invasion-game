import sys
import pygame

class AlienInvasion:
    """Class for managing game resources and behaviour """

    def __init__(self):
        """Initializes the game and creates game resources"""
        pygame.init()

        self.screen = pygame.display.set_mode((1200, 800))
        pygame.display.set_caption("Alien Invasion")

    def run_game(self):
        """Runs the game's main cycle"""
        while True:
            # Keyboard and mouse event handling
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    sys.exit()

            # Displaying the last rendered frame
            pygame.display.flip()

if __name__ == "__main__":
    # Create an instance and start the game
    ai = AlienInvasion()
    ai.run_game()