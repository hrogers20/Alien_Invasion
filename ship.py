"""
Program: Alien Invasion
Author: Hannah Rogers
Purpose: Manage the player's ship and movement.
Resources: Alien Invasion starter code provided for class.
Date Updated: December 15, 2026
"""

from pathlib import Path
import pygame


class Ship:
    """Represent the player's spaceship."""
    
    def __init__(self, screen, settings):
        """Initialize the ship's image, position, and movement."""
        self.screen = screen
        self.settings = settings
        self.image = pygame.image.load("Assets/images/ship.png").convert_alpha()
        self.image = pygame.transform.scale(self.image, (60, 60))
        self.moving_right = False
        self.moving_left = False

        self.rect = self.image.get_rect()
        self.rect.midbottom = self.screen.get_rect().midbottom


    
    def update(self):
        """Move the ship based on keyboard input."""
        if self.moving_right and self.rect.right < self.screen.get_rect().right:
            self.rect.x += self.settings.ship_speed

        if self.moving_left and self.rect.left > 0:
            self.rect.x -= self.settings.ship_speed

      
    def draw_ship(self):
        """Draw the ship on the game screen."""
        self.screen.blit(self.image, self.rect)

