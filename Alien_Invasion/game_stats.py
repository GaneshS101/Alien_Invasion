"""
GameStats class for Alien Invasion.
Author: Ganesh Srinivas Sagi
Purpose: Keeps track of score, level, and lives left.
Date: July 30, 2025
"""

class GameStats:
    """Tracks score, level, and lives."""
    def __init__(self, ai_game):
        """Set up starting values and get settings."""
        self.settings = ai_game.settings
        self.reset_stats()

    def reset_stats(self):
        """Reset score, level, and lives."""
        self.ships_left = self.settings.number_of_lives
        self.score = 0
        self.level = 1
