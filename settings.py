class Settings:
    """Class that stores all the settings for the game 'Alien Invasion'"""

    def __init__(self):
        """Initializes game settings"""
        # Window parameters
        self.screen_width = 1200
        self.screen_height = 800
        self.bg_colour = (230, 230, 230)
        # Spaceship parameters
        self.spaceship_speed = 2.0
        # Bullets parameters
        self.bullet_speed = 3.0
        self.bullet_width = 3
        self.bullet_height = 15
        self.bullet_colour = (255, 60, 60)
        self.bullets_allowed = 3
        # Aliens parameters
        self.alien_speed = 1.5
        self.fleet_drop_speed = 10
        # Game acceleration rate
        self.speedup_scale = 1.3
        # Points increase rate
        self.score_scale = 1.5
        self.initialize_dynamic_settings()

    def initialize_dynamic_settings(self):
        """Initializes settings that change during the game"""
        self.spaceship_speed = 2.0
        self.bullet_speed = 3.0
        self.alien_speed = 1.5

        # fleet_direction = 1 identifies movement to the right; -1 to the left
        self.fleet_direction = 1
        self.spaceship_limit = 3

        # Scoring points
        self.alien_points = 50

    def increase_speed(self):
        """Increases speed settings and points for hitting the aliens"""
        self.spaceship_speed *= self.speedup_scale
        self.bullet_speed *= self.speedup_scale
        self.alien_speed *= self.speedup_scale
        self.alien_points = int(self.alien_points * self.score_scale)