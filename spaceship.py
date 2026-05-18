import pygame
from pygame.sprite import Sprite

class Spaceship(Sprite):
    """Class for spaceship control"""

    def __init__(self, ai_game):
        """Initializes spaceship and sets its initial position"""
        super().__init__()
        self.screen = ai_game.screen
        self.settings = ai_game.settings
        self.screen_rect = ai_game.screen.get_rect()

        # Uploads spaceship image and gets a rectangle
        self.image = pygame.image.load("images/spaceship.bmp")
        self.rect = self.image.get_rect()

        # New spaceship appears at the bottom of the window
        self.rect.midbottom = self.screen_rect.midbottom

        # Storing the spaceship's center coordinate as a float
        self.x = float(self.rect.x)

        # Movement flag: starting from still spaceship
        self.moving_right = False
        self.moving_left = False

    def update(self):
        """Updates spaceship position considering flag"""
        # Updating the x attribute, not rect
        if self.moving_right and self.rect.right < self.screen_rect.right:
            self.x += self.settings.spaceship_speed
        if self.moving_left and self.rect.left > 0:
            self.x -= self.settings.spaceship_speed

        # Updating the rect attribute based on self.x
        self.rect.x = self.x

    def blitme(self):
        """Draws spaceship in current position"""
        self.screen.blit(self.image, self.rect)

    def center_spaceship(self):
        """Positions the spaceship in the bottom middle of the screen"""
        self.rect.midbottom = self.screen_rect.midbottom
        self.x = float(self.rect.x)