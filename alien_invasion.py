import sys
import pygame
from settings import Settings
from spaceship import Spaceship

class AlienInvasion:
    """Class for managing game resources and behaviour """

    def __init__(self):
        """Initializes the game and creates game resources"""
        pygame.init()
        self.clock = pygame.time.Clock()
        self.settings = Settings()

        self.screen = pygame.display.set_mode((self.settings.screen_width, self.settings.screen_height))
        pygame.display.set_caption("Alien Invasion")

        self.spaceship = Spaceship(self)
        
        # Setting background colour
        self.bg_colour = (230, 230, 230)

    def run_game(self):
        """Runs the game's main cycle"""
        while True:
            # Keyboard and mouse event handling
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    sys.exit()

            # Background colour changes after each cycle iteration
            self.screen.fill(self.settings.bg_colour)
            self.spaceship.blitme()

            # Displaying the last rendered frame
            pygame.display.flip()
            self.clock.tick(60)

if __name__ == "__main__":
    # Create an instance and start the game
    ai = AlienInvasion()
    ai.run_game()