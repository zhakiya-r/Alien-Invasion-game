import pygame
from pygame.sprite import Sprite

class Alien(Sprite):
    """Class representing a single alien"""

    def __init__(self, ai_game):
        super().__init__()
        self.screen = ai_game.screen

        # Uploading an image of the alien and setting the attribute rect
        self.image = pygame.image.load("images/alien.bmp")
        self.rect = self.image.get_rect()

        # Every new alien appears in the upper left corner
        self.rect.x = self.rect.width
        self.rect.y = self.rect.height

        # Saving the exact horizontal position of the alien
        self.x = float(self.rect.x)