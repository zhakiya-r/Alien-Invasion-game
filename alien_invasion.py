import sys
from time import sleep

import pygame

from settings import Settings
from game_stats import GameStats
from scoreboard import Scoreboard
from button import Button
from spaceship import Spaceship
from bullet import Bullet
from alien import Alien

class AlienInvasion:
    """Class for managing game resources and behaviour """

    def __init__(self):
        """Initializes the game and creates game resources"""
        pygame.init()
        self.clock = pygame.time.Clock()
        self.settings = Settings()

        self.screen = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)
        self.settings.screen_width = self.screen.get_rect().width
        self.settings.screen_height = self.screen.get_rect().height
        pygame.display.set_caption("Alien Invasion")

        self.stats = GameStats(self)
        self.sb = Scoreboard(self)
        self.spaceship = Spaceship(self)
        self.bullets = pygame.sprite.Group()
        self.aliens = pygame.sprite.Group()

        self._create_fleet()
        
        # Setting background colour
        self.bg_colour = (230, 230, 230)

        # The game runs in inactive status
        self.game_active = False

        # Creating 'Play' button
        self.play_button = Button(self, "Play")

    def run_game(self):
        """Runs the game's main cycle"""
        while True:
            self._check_events()
            if self.game_active:
                self.spaceship.update()
                self._update_bullets()
                self._update_aliens()
            self._update_screen()
            self.clock.tick(60)
    
    def _check_events(self):
        """Handles keyboard input and mouse events"""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                sys.exit()
            elif event.type == pygame.MOUSEBUTTONDOWN:
                mouse_pos = pygame.mouse.get_pos()
                self._check_play_button(mouse_pos)
            elif event.type == pygame.KEYDOWN:
                self._check_keydown_events(event)
            elif event.type == pygame.KEYUP:
                self._check_keyup_events(event)

    def _check_play_button(self, mouse_pos):
        """Starts new game when 'Play' button is clicked"""
        button_clicked = self.play_button.rect.collidepoint(mouse_pos)
        if button_clicked and not self.game_active:
            # Resetting game settings
            self.settings.initialize_dynamic_settings()
            # Resetting game stats
            self.stats.reset_stats()
            self.sb.prep_score()
            self.sb.prep_level()
            self.sb.prep_spaceships()
            self.game_active = True
            # Cursor is hidden
            pygame.mouse.set_visible(False)

            # Clearing 'aliens' and 'bullets' groups
            self.bullets.empty()
            self.aliens.empty()

            # Creating a new fleet and positioning the spaceship in the bottom middle
            self._create_fleet()
            self.spaceship.center_spaceship()

    def _check_keydown_events(self, event):
        """Reacts to pressing key"""
        if event.key == pygame.K_RIGHT:
            self.spaceship.moving_right = True
        elif event.key == pygame.K_LEFT:
            self.spaceship.moving_left = True
        elif event.key == pygame.K_q:
            sys.exit()
        elif event.key == pygame.K_SPACE:
            self._fire_bullet()

    def _check_keyup_events(self, event):
        """Reacts to releasing key"""
        if event.key == pygame.K_RIGHT:
            self.spaceship.moving_right = False
        elif event.key == pygame.K_LEFT:
            self.spaceship.moving_left = False

    def _fire_bullet(self):
        """Creates a new bullet and adds it in bullets group"""
        if len(self.bullets) < self.settings.bullets_allowed:
            new_bullet = Bullet(self)
            self.bullets.add(new_bullet)

    def _update_bullets(self):
        """Updates bullet positions and removes old bullets"""
        # Updating bullet positions
        self.bullets.update()
        # Removing bullets that are out of screen
        for bullet in self.bullets.copy():
            if bullet.rect.bottom <= 0:
                self.bullets.remove(bullet)

        self._check_bullet_alien_collisions()
        
    def _check_bullet_alien_collisions(self):
        """Processes collisions of bullets with aliens"""
        # Deleting bullets and aliens that collide with each other
        collisions = pygame.sprite.groupcollide(self.bullets, self.aliens, True, True)
        if collisions:
            for aliens in collisions.values():
                self.stats.score += self.settings.alien_points * len(aliens)
            self.sb.prep_score()
            self.sb.check_high_score()
        if not self.aliens:
            # Destroying existing bullets and creating a new fleet
            self.bullets.empty()
            self._create_fleet()
            self.settings.increase_speed()
            # Increasing the level
            self.stats.level += 1
            self.sb.prep_level()

    def _update_aliens(self):
        """Checks if the fleet reached the edge of the screen
        and updates the positions of all aliens in the fleet"""
        self._check_fleet_edges()
        self.aliens.update()
        # Checking collisions "spaceship - alien"
        if pygame.sprite.spritecollideany(self.spaceship, self.aliens):
            self._spaceship_hit()
        # Checking if aliens reached the bottom edge of the screen
        self._check_aliens_bottom()

    def _create_fleet(self):
        """Creates alien fleet"""
        # Creating an alien
        alien = Alien(self)
        alien_width, alien_height = alien.rect.size

        current_x, current_y = alien_width, alien_height
        while current_y < (self.settings.screen_height - 3 * alien_height):
            while current_x < (self.settings.screen_width - 2 * alien_width):
                self._create_alien(current_x, current_y)
                current_x += 2 * alien_width
            
            # End of row: resets x-position and increments y-position
            current_x = alien_width
            current_y += 2 * alien_height

    def _create_alien(self, x_position, y_position):
        """Creates an alien at certain position"""
        new_alien = Alien(self)
        new_alien.x = x_position
        new_alien.rect.x = x_position
        new_alien.rect.y = y_position
        self.aliens.add(new_alien)

    def _check_fleet_edges(self):
        """Reacts if aliens reach the edge of the screen"""
        for alien in self.aliens.sprites():
            if alien.check_edges():
                self._change_fleet_direction()
                break

    def _change_fleet_direction(self):
        """Drops the fleet and changes its direction"""
        for alien in self.aliens.sprites():
            alien.rect.y += self.settings.fleet_drop_speed
        self.settings.fleet_direction *= -1

    def _spaceship_hit(self):
        """Processes the collision of the spaceship with aliens"""
        if self.stats.spaceships_left > 0:
            # Decreasing spaceships_left and updating the panel
            self.stats.spaceships_left -= 1
            self.sb.prep_spaceships()
            # Clearing groups 'aliens' and 'bullets'
            self.aliens.empty()
            self.bullets.empty()
            # Creating a new fleet and positioning the spaceship in the bottom middle
            self._create_fleet()
            self.spaceship.center_spaceship()
            # Pause
            sleep(0.5)
        else:
            self.game_active = False
            # Cursor is visible again
            pygame.mouse.set_visible(True)

    def _check_aliens_bottom(self):
        """Checks if aliens reached the bottom edge of the screen"""
        for alien in self.aliens.sprites():
            if alien.rect.bottom >= self.settings.screen_height:
                self._spaceship_hit()
                break

    def _update_screen(self):
        """Updates the screen and renders the new display"""
        self.screen.fill(self.settings.bg_colour)
        for bullet in self.bullets.sprites():
            bullet.draw_bullet()
        self.spaceship.blitme()
        self.aliens.draw(self.screen)
        self.sb.show_score()

        # Button 'Play' is shown iff the game is inactive
        if not self.game_active:
            self.play_button.draw_button()

        pygame.display.flip()

if __name__ == "__main__":
    # Creates an instance and starts the game
    ai = AlienInvasion()
    ai.run_game()