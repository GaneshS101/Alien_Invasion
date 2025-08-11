"""
AlienInvasion class to manage the overall game functionality.
Author: Ganesh Srinivas Sagi
Purpose: Set up the game, handle events, manage the game loop, and update game objects (like ship, aliens, and bullets).
Date: July 30, 2025
"""

import sys
import pygame
from time import sleep
from settings import Settings
from ship import Ship
from bullet import Bullet
from alien import Alien
from game_stats import GameStats
from button import Button
from scoreboard import Scoreboard

class AlienInvasion:
    """Overall class to manage game operations."""

    def __init__(self):
        """Initialize game settings, screen, ship, and stats."""
        pygame.init()
        self.settings = Settings()
        self.clock = pygame.time.Clock()
        self.screen = pygame.display.set_mode((self.settings.dimensions))
        self.ship = Ship(self)
        self.bullets = pygame.sprite.Group()
        self.aliens = pygame.sprite.Group()
        self.stats = GameStats(self)
        self.scoreboard = Scoreboard(self)
        self.game_active = False
        self.play_button = Button(self, "Play")

        self._create_fleet()
        pygame.display.set_caption("Alien Invasion!")

    def _check_events(self):
        """Respond to keypresses and mouse events."""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                sys.exit()
            elif event.type == pygame.KEYDOWN:
                self._check_keydown_events(event)
            elif event.type == pygame.KEYUP:
                self._check_keyup_events(event)
            elif event.type == pygame.MOUSEBUTTONDOWN:
                mouse_pos = pygame.mouse.get_pos()
                self._check_play_button(mouse_pos)

    def _check_keydown_events(self, event):
        """Respond to key presses."""
        if event.key == pygame.K_RIGHT:
            self.ship.moving_right = True
        elif event.key == pygame.K_LEFT:
            self.ship.moving_left = True
        elif event.key == pygame.K_SPACE:
            self._fire_bullet()
        elif event.key == pygame.K_q:
            sys.exit()

    def _check_keyup_events(self, event):
        """Respond to key releases."""
        if event.key == pygame.K_RIGHT:
            self.ship.moving_right = False
        elif event.key == pygame.K_LEFT:
            self.ship.moving_left = False

    def _update_screen(self):
        """Update screen and draw game objects."""
        self.screen.fill(self.settings.bg_color)
        for bullet in self.bullets.sprites():
            bullet.draw_bullet()

        self.ship.blitme()
        self.aliens.draw(self.screen)

        self.scoreboard.show_score()

        if not self.game_active:
            self.play_button.draw_button()

        pygame.display.flip()

    def _fire_bullet(self):
        """Create a new bullet and add it to the bullets group."""
        if self.game_active and len(self.bullets) < self.settings.bullets_allowed:
            self.bullets.add(Bullet(self))

    def _delete_bullets(self):
        """Remove bullets that have gone off the screen."""
        for bullet in self.bullets.copy():
            if bullet.rect.bottom <= 0:
                self.bullets.remove(bullet)

    def _create_alien(self, x_coord, y_coord):
        """Create a single alien and place it in the fleet."""
        new_alien = Alien(self)
        new_alien.x = x_coord
        new_alien.rect.x = x_coord
        new_alien.y = y_coord
        new_alien.rect.y = y_coord
        self.aliens.add(new_alien)

    def _ship_hit(self):
        """Handle the ship being hit by an alien."""
        if self.stats.ships_left > 0:
            self.stats.ships_left -= 1
            self.scoreboard.prep_ships()
            self.bullets.empty()
            self.aliens.empty()
            self._create_fleet()
            self.ship.center_ship()
            sleep(0.5)
        else:
            self.game_active = False
            pygame.mouse.set_visible(True)

    def _check_aliens_bottom(self):
        """Check if any aliens have reached the bottom of the screen."""
        for alien in self.aliens.sprites():
            if alien.rect.bottom >= self.settings.screen_height:
                self._ship_hit()
                break

    def _update_aliens(self):
        """Update positions of all aliens in the fleet."""
        self._check_fleet_edges()
        self.aliens.update()
        if pygame.sprite.spritecollideany(self.ship, self.aliens):
            self._ship_hit()
        else:
            self._check_aliens_bottom()

    def _update_bullets(self):
        """Update position of bullets and remove old ones."""
        self.bullets.update()
        self._delete_bullets()

    def _check_bullet_alien_collisions(self):
        """Check for bullet-alien collisions."""
        collisions = pygame.sprite.groupcollide(self.bullets, self.aliens, True, True)
        if collisions:
            self.stats.score += len(collisions) * self.settings.alien_points
            self.scoreboard.prep_score()

        if not self.aliens:
            self.bullets.empty()
            self._create_fleet()
            self.settings.level_up()
            self.stats.level += 1
            self.scoreboard.prep_level()

    def _update_ship(self):
        """Update the ship's position based on movement."""
        self.ship.update()

    def _change_fleet_direction(self):
        """Drop the fleet and change its direction."""
        for alien in self.aliens.sprites():
            alien.rect.y += self.settings.fleet_drop_speed

        self.settings.fleet_direction *= -1

    def _check_fleet_edges(self):
        """Check if any alien is at the edge of the screen."""
        for alien in self.aliens.sprites():
            if alien.check_edges():
                self._change_fleet_direction()
                break

    def _create_fleet(self):
        """Create the fleet of aliens."""
        alien = Alien(self)
        alien_width, alien_height = alien.rect.size
        current_x, current_y = alien_width, alien_height
        while current_y < (self.settings.screen_height - 3 * alien_height):
            while current_x < self.settings.screen_width - 2 * alien_width:
                self._create_alien(current_x, current_y)
                current_x += 2 * alien_width

            current_y += 2 * alien_height
            current_x = alien_width

    def _check_play_button(self, mouse_pos):
        """Check if the play button is clicked and start a new game."""
        is_button_clicked = self.play_button.rect.collidepoint(mouse_pos)
        if is_button_clicked and not self.game_active:
            self.settings.initialize_dynamic_settings()
            self.stats.reset_stats()
            self.scoreboard.prep_level()
            self.scoreboard.prep_score()
            self.scoreboard.prep_ships()

            self.bullets.empty()
            self.aliens.empty()

            self._create_fleet()
            self.ship.center_ship()
            pygame.mouse.set_visible(False)

            self.game_active = True

    def run_game(self):
        """Start the game loop."""
        while True:
            self._check_events()

            if self.game_active:
                self._update_aliens()
                self._update_bullets()
                self._check_bullet_alien_collisions()
                self._update_ship()

            self._update_screen()
            self.clock.tick(self.settings.clock_tick)

if __name__ == '__main__':
    ai = AlienInvasion()
    ai.run_game()
