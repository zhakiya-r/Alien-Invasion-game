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
            self._check_events()
            self._update_screen()
            self.clock.tick(60)
    
    def _check_events(self):
        """Handles keyboard input and mouse events"""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                sys.exit()

    def _update_screen(self):
        """Updates the screen and renders the new display"""
        self.screen.fill(self.settings.bg_colour)
        self.spaceship.blitme()

        pygame.display.flip()

if __name__ == "__main__":
    # Creates an instance and starts the game
    ai = AlienInvasion()
    ai.run_game()