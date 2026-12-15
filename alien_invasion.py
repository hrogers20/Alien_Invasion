
"""
Program: Alien Invasion
Author: Hannah Rogers
Purpose: Runs the Alien Invasion game with custom zigzag alien
         movement, double-shot bullets, and rapid-fire mechanics.
Resources: Alien Invasion starter code provided for class.
Date Updated: December 14, 2026
"""


from pathlib import Path
import sys
import pygame
from ship import Ship
from bullet import Bullet
from alien import Alien
from alien_fleet import AlienFleet
from game_stats import GameStats
from settings import Settings
from button import Button
from scoreboard import Scoreboard


class AlienInvasion:
    """Manage the Alien Invasion game and its custom mechanics."""

    def __init__(self):
        """Initialize the game window, settings, sprites, and sound."""

        pygame.init()
        self.clock = pygame.time.Clock()
        self.settings = Settings()
        self.screen = pygame.display.set_mode(
            (self.settings.screen_width, self.settings.screen_height)
        )
        pygame.display.set_caption("Alien Invasion - Track 1 Mechanics")
        self.ship = Ship(self.screen, self.settings)
        self.bullets = pygame.sprite.Group()
        self.rapid_fire = False
        self.rapid_fire_start = 0
        self.last_rapid_shot = 0
        self.fleet = AlienFleet(self.screen, self.settings)
        self.aliens = self.fleet.aliens
        self.stats = GameStats()
        self.scoreboard = Scoreboard(self.screen, self.stats)
        self.play_button = Button(self.screen)
        self.fleet.create_fleet()
        self.laser_sound = pygame.mixer.Sound(
            Path(__file__).resolve().parent / "Assets" / "sound" / "laser.mp3"
        )

    def run_game(self):
        """Run the main game loop and update the game screen."""

        while True:
            self._check_events()

            if self.stats.game_active:
                self._update_game()

            self._update_screen()
            self.clock.tick(60)

    def _check_events(self):
        """Handle keyboard, mouse, and game quit events."""

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            elif event.type == pygame.MOUSEBUTTONDOWN:
                mouse_pos = pygame.mouse.get_pos()
                if self.play_button.rect.collidepoint(mouse_pos):
                    if not self.stats.game_active:
                        self.stats.reset_stats()
                        self.rapid_fire = False
                        self.rapid_fire_start = 0
                        self.last_rapid_shot = 0
                        self.settings.initialize_dynamic_settings()
                        self.bullets.empty()
                        self.aliens.empty()
                        self.fleet.create_fleet()
                        self.ship.rect.midbottom = self.screen.get_rect().midbottom
                        self.ship.moving_left = False
                        self.ship.moving_right = False
                        self.stats.game_active = True
                        pygame.mouse.set_visible(False)
            elif event.type == pygame.KEYDOWN and self.stats.game_active:
                if event.key == pygame.K_RIGHT:
                    self.ship.moving_right = True
                elif event.key == pygame.K_LEFT:
                    self.ship.moving_left = True
                elif event.key == pygame.K_r:
                    self.rapid_fire = True
                    self.rapid_fire_start = pygame.time.get_ticks()
                elif event.key == pygame.K_SPACE:
                    if len(self.bullets) <= self.settings.bullets_allowed - 2:
                        left_bullet = Bullet(self.ship, self.screen, self.settings)
                        right_bullet = Bullet(self.ship, self.screen, self.settings)

                        left_bullet.rect.x -= 15
                        right_bullet.rect.x += 15

                        self.bullets.add(left_bullet, right_bullet)
                        self.last_rapid_shot = pygame.time.get_ticks()
                        self.laser_sound.play()
            
            elif event.type == pygame.KEYUP:
                if event.key == pygame.K_RIGHT:
                    self.ship.moving_right = False
                elif event.key == pygame.K_LEFT:
                    self.ship.moving_left = False
    
    def _update_game(self):
        """Update the ship, alien fleet, bullets, and collisions."""

        self.ship.update()
        self.fleet.update_fleet()
        self.bullets.update()
        
        if self.rapid_fire:
            if pygame.time.get_ticks() - self.rapid_fire_start >= 5000:
                self.rapid_fire = False
        if (self.rapid_fire
                and pygame.time.get_ticks() - self.last_rapid_shot >= 200
                and len(self.bullets) <= self.settings.bullets_allowed - 2):
            left_bullet = Bullet(self.ship, self.screen, self.settings)
            right_bullet = Bullet(self.ship, self.screen, self.settings)

            left_bullet.rect.x -= 15
            right_bullet.rect.x += 15

            self.bullets.add(left_bullet, right_bullet)
            self.last_rapid_shot = pygame.time.get_ticks()
        aliens_hit = check_bullet_alien_collisions(
            self.bullets, self.aliens, self.fleet, self.stats
        )
        self.stats.score += aliens_hit * 50
        if self.stats.score > self.stats.high_score:
            self.stats.high_score = self.stats.score
        if self.stats.score > self.stats.max_score:
            self.stats.max_score = self.stats.score
        
        check_ship_alien_collisions(
            self.ship, self.aliens, self.bullets,
            self.stats, self.screen, self.settings, self.fleet

         )

        for bullet in self.bullets.copy():
            if bullet.rect.bottom < 0:
                self.bullets.remove(bullet)

    
    def _update_screen(self):
        """Draw the game objects and refresh the display."""

        self.screen.fill(self.settings.bg_color)
        self.ship.draw_ship()

        for alien in self.aliens:
           alien.draw_alien()

        for bullet in self.bullets:
            bullet.draw_bullet()

        if not self.stats.game_active:
            self.play_button.draw_button()
        
        self.scoreboard.draw_scoreboard(self.rapid_fire)
        pygame.display.flip()




def check_bullet_alien_collisions(bullets, aliens, fleet, stats):
    """Handle bullet-alien collisions and create a new fleet when cleared."""

    collisions = pygame.sprite.groupcollide(
        bullets, aliens, True, True
    )

    if len(aliens) == 0:
        bullets.empty()
        fleet.settings.increase_speed()
        fleet.create_fleet()
        stats.level += 1

    return sum(len(hit_aliens) for hit_aliens in collisions.values())


def check_ship_alien_collisions(ship, aliens, bullets, stats, screen, settings, fleet):
    """Handle ship collisions with aliens and update remaining lives."""

    for alien in aliens:
        if (ship.rect.colliderect(alien.rect)
                or alien.rect.bottom >= settings.screen_height):
            stats.ships_left -= 1
            print("Lives left:", stats.ships_left)

            if stats.ships_left == 0:
                stats.game_active = False
                pygame.mouse.set_visible(True)

            ship.rect.midbottom = screen.get_rect().midbottom
            bullets.empty()
            aliens.empty()
            fleet.create_fleet()
            break



if __name__ == "__main__":
    game = AlienInvasion()
    game.run_game()

