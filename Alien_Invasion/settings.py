"""
Settings class for Alien Invasion game.
Author: Ganesh Srinivas Sagi
Purpose: Store all game settings, including screen, ship, bullet, and alien settings.
Date: July 30, 2025
"""

class Settings:
    """Manage game settings and scaling for difficulty."""

    def __init__(self):
        """Initialize static settings."""
        self.clock_tick = 120
        self.screen_width = 900
        self.screen_height = 600
        self.dimensions = (self.screen_width, self.screen_height)
        self.bg_color = (51,82,48)
        self.bullet_width = 5000
        self.bullet_height = 15
        self.bullet_color = (46, 46, 153)
        self.bullets_allowed = 10
        self.number_of_lives = 3
        self.speedup_scale = 1.1
        self.score_scale = 1.5
        self.initialize_dynamic_settings()
    
    def initialize_dynamic_settings(self):
        """Initialize settings that change during the game."""
        self.ship_speed = 3
        self.bullet_speed = 2.0
        self.alien_speed = 1.0
        self.fleet_drop_speed = 15
        self.alien_points = 50
        self.fleet_direction = 1
    
    def level_up(self):
        """Increase game speed and alien points for a new level."""
        self.ship_speed *= self.speedup_scale
        self.bullet_speed *= self.speedup_scale
        self.alien_speed *= self.speedup_scale
        self.fleet_drop_speed *= self.speedup_scale
        self.alien_points = int(self.alien_points * self.score_scale)
