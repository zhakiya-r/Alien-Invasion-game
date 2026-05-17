import pygame.font

class Button:
    """Class for creating buttons in the game"""

    def __init__(self, ai_game, msg):
        """Initializes button attributes"""
        self.screen = ai_game.screen
        self.screen_rect = self.screen.get_rect()

        # Setting button sizes and options
        self.width, self.height = 200, 50
        self.button_colour = (0, 135, 0)
        self.text_colour = (255, 255, 255)
        self.font = pygame.font.SysFont(None, 48)

        # Creating button's rect object and adjusting it in the center
        self.rect = pygame.Rect(0, 0, self.width, self.height)
        self.rect.center = self.screen_rect.center

        # Button message is created only once
        self._prep_msg(msg)

    def _prep_msg(self, msg):
        """Turns msg into rectangle and adjusts the text in the center"""
        self.msg_image = self.font.render(msg, True, self.text_colour, self.button_colour)
        self.msg_image_rect = self.msg_image.get_rect()
        self.msg_image_rect.center = self.rect.center

    def draw_button(self):
        """Shows empty button and message"""
        self.screen.fill(self.button_colour, self.rect)
        self.screen.blit(self.msg_image, self.msg_image_rect)