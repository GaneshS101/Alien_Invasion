"""
Ship class for Alien Invasion game.
Author: Ganesh Srinivas Sagi
Purpose: Handles the player's ship movement and drawing.
Date: July 30, 2025
"""

import pygame
from settings import Settings
from pygame.sprite import Sprite

class Ship(Sprite):
    """Controls the player's ship."""

    def __init__(self, ai_game):
        """Set up the ship and its starting position."""
        super().__init__()
        
        self.screen = ai_game.screen
        self.settings = ai_game.settings
        self.screen_rect = ai_game.screen.get_rect()

        self.image = pygame.image.load('Alien_Invasion/images/ship.png')
        self.rect = self.image.get_rect()

        self.rect.midbottom = self.screen_rect.midbottom

        self.moving_right = False
        self.moving_left = False

        self.x = float(self.rect.x)

    def blitme(self):
        """Draw the ship on the screen."""
        self.screen.blit(self.image, self.rect)

    def update(self):
        """Update the ship's position based on movement flags."""
        if self.moving_right and self.rect.right < self.screen_rect.right:
            self.x += self.settings.ship_speed
        elif self.moving_left and self.rect.left > 0:
            self.x -= self.settings.ship_speed

        self.rect.x = self.x

    def center_ship(self):
        """Center the ship at the bottom of the screen."""
        self.rect.midbottom = self.screen_rect.midbottom
        self.x = float(self.rect.x)
