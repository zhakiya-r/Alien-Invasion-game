class GameStats:
    """Tracks stats for the game 'Alien Invasion'"""

    def __init__(self, ai_game):
        """Initializes statistics"""
        self.settings = ai_game.settings
        self.reset_stats()

    def reset_stats(self):
        """Initializes changing statistics during the game"""
        self.spaceships_left = self.settings.spaceship_limit