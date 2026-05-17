class Settings:
    """Class that stores all the settings for the game 'Alien Invasion'"""

    def __init__(self):
        """Initializes game settings"""
        # Window parameters
        self.screen_width = 1200
        self.screen_height = 800
        self.bg_colour = (230, 230, 230)
        self.spaceship_speed = 1.5
        self.bullet_speed = 2.5
        self.bullet_width = 3
        self.bullet_height = 15
        self.bullet_colour = (255, 60, 60)
        self.bullets_allowed = 3
        self.alien_speed = 1.0
        self.fleet_drop_speed = 10
        # fleet_direction = 1 identifies movement to the right; -1 to the left
        self.fleet_direction = 1
        self.spaceship_limit = 3