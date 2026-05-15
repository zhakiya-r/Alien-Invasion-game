import pygame

class Spaceship:
    """Class for spaceship control"""

    def __init__(self, ai_game):
        """Initializes spaceship and sets its initial position"""
        self.screen = ai_game.screen
        self.screen_rect = ai_game.screen.get_rect()

        # Uploads spaceship image and gets a rectangle
        self.image = pygame.image.load("images/spaceship.bmp")
        self.rect = self.image.get_rect()

        # New spaceship appears at the bottom of the window
        self.rect.midbottom = self.screen_rect.midbottom

    def blitme(self):
        """Draws spaceship in current position"""
        self.screen.blit(self.image, self.rect)