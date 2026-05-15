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

        self.screen = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)
        self.settings.screen_width = self.screen.get_rect().width
        self.settings.screen_height = self.screen.get_rect().height
        pygame.display.set_caption("Alien Invasion")

        self.spaceship = Spaceship(self)
        
        # Setting background colour
        self.bg_colour = (230, 230, 230)

    def run_game(self):
        """Runs the game's main cycle"""
        while True:
            self._check_events()
            self.spaceship.update()
            self._update_screen()
            self.clock.tick(60)
    
    def _check_events(self):
        """Handles keyboard input and mouse events"""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                sys.exit()
            elif event.type == pygame.KEYDOWN:
                self._check_keydown_events(event)
            elif event.type == pygame.KEYUP:
                self._check_keyup_events(event)

    def _check_keydown_events(self, event):
        """Reacts to pressing key"""
        if event.key == pygame.K_RIGHT:
            self.spaceship.moving_right = True
        elif event.key == pygame.K_LEFT:
            self.spaceship.moving_left = True
        elif event.key == pygame.K_q:
            sys.exit()

    def _check_keyup_events(self, event):
        """Reacts to releasing key"""
        if event.key == pygame.K_RIGHT:
            self.spaceship.moving_right = False
        elif event.key == pygame.K_LEFT:
            self.spaceship.moving_left = False

    def _update_screen(self):
        """Updates the screen and renders the new display"""
        self.screen.fill(self.settings.bg_colour)
        self.spaceship.blitme()

        pygame.display.flip()

if __name__ == "__main__":
    # Creates an instance and starts the game
    ai = AlienInvasion()
    ai.run_game()