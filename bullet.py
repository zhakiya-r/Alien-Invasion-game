import pygame
from pygame.sprite import Sprite

class Bullet(Sprite):
    """Class for bullet control"""

    def __init__(self, ai_game):
        """Creates bullet objects in the current spaceship position"""
        super().__init__()
        self.screen = ai_game.screen
        self.settings = ai_game.settings
        self.colour = self.settings.bullet_colour

        # Creating a bullet at position (0, 0) and assigning the correct position
        self.rect = pygame.Rect(0, 0, self.settings.bullet_width, self.settings.bullet_height)
        self.rect.midtop = ai_game.spaceship.rect.midtop

        # The bullet position is stored as a float format
        self.y = float(self.rect.y)

    def update(self):
        """Moves a bullet in the y-coordinate"""
        # Updating the exact position of a bullet
        self.y -= self.settings.bullet_speed
        # Updating the position of the rectangle
        self.rect.y = self.y

    def draw_bullet(self):
        """Shows a bullet on screen"""
        pygame.draw.rect(self.screen, self.colour, self.rect)