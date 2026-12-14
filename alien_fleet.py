
"""
Program: Alien Invasion
Author: Hannah Rogers
Purpose: Creates and manages the alien fleet, including movement
         and changing direction at screen edges.
Resources: Alien Invasion starter code provided for class.
Date Updated: December 13, 2026
"""

import pygame
from alien import Alien


class AlienFleet:
    """Creates and manages the alien fleet and its movement."""

    def __init__(self, screen, settings):
        """Initialize the fleet with the screen, settings, and alien group."""

        self.screen = screen
        self.settings = settings
        self.aliens = pygame.sprite.Group()

    def create_fleet(self):
        """Create three rows of aliens and position them on the screen."""

        for row in range(3):
            for i in range(10):
                alien = Alien(self.screen, self.settings)
                alien.rect.x = 50 + i * 100
                alien.rect.y = 120 + row * 80
                alien.x = float(alien.rect.x)
                self.aliens.add(alien)
    
    def update_fleet(self):
        """Update alien positions and reverse the fleet at screen edges."""

        self.aliens.update()

        for alien in self.aliens:
            if alien.check_edges():
                for a in self.aliens:
                    a.direction *= -1
                    a.rect.y += self.settings.fleet_drop_speed
                break


