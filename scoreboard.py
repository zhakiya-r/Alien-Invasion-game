import pygame.font
from pygame.sprite import Group

from spaceship import Spaceship

class Scoreboard:
    """Class that shows the game information"""

    def __init__(self, ai_game):
        """Initializes score-related attributes"""
        self.ai_game = ai_game
        self.screen = ai_game.screen
        self.screen_rect = self.screen.get_rect()
        self.settings = ai_game.settings
        self.stats = ai_game.stats

        # Score font settings
        self.text_colour = (30, 30, 30)
        self.font = pygame.font.SysFont(None, 48)

        # Preparing output score image
        self.prep_score()
        self.prep_high_score()
        self.prep_level()
        self.prep_spaceships()

    def prep_score(self):
        """Turns current score into graphic image"""
        rounded_score = round(self.stats.score, -1)
        score_str = f"{rounded_score:,}"
        self.score_image = self.font.render(score_str, True, self.text_colour, self.settings.bg_colour)

        # Displaying the score in the top right corner of the screen
        self.score_rect = self.score_image.get_rect()
        self.score_rect.right = self.screen_rect.right - 20
        self.score_rect.top = 20

    def prep_high_score(self):
        """Turns high score into graphic image"""
        high_score = round(self.stats.high_score, -1)
        high_score_str = f"{high_score:,}"
        self.high_score_image = self.font.render(high_score_str, True, self.text_colour, self.settings.bg_colour)

        # Displaying the high score on the top middle of the screen
        self.high_score_rect = self.high_score_image.get_rect()
        self.high_score_rect.centerx = self.screen_rect.centerx
        self.high_score_rect.top = self.score_rect.top

    def check_high_score(self):
        """Checks if the record is broken"""
        if self.stats.score > self.stats.high_score:
            self.stats.high_score = self.stats.score
            self.prep_high_score()

    def prep_level(self):
        """Turns level into graphic image"""
        level_str = f"lvl {self.stats.level}"
        self.level_image = self.font.render(level_str, True, self.text_colour, self.settings.bg_colour)

        # Displaying the current level under the current score
        self.level_rect = self.level_image.get_rect()
        self.level_rect.right = self.score_rect.right
        self.level_rect.top = self.score_rect.bottom + 10

    def prep_spaceships(self):
        """Gives the quantity of spaceships left"""
        self.spaceships = Group()
        for spaceship_number in range(self.stats.spaceships_left):
            spaceship = Spaceship(self.ai_game)
            spaceship.rect.x = 10 + spaceship_number * spaceship.rect.width
            spaceship.rect.y = 10
            self.spaceships.add(spaceship)

    def show_score(self):
        """Displays spaceships left, current score, high score and level on the screen"""
        self.screen.blit(self.score_image, self.score_rect)
        self.screen.blit(self.high_score_image, self.high_score_rect)
        self.screen.blit(self.level_image, self.level_rect)
        self.spaceships.draw(self.screen)