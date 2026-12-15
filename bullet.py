"""
Program: Alien Invasion
Author: Hannah Rogers
Purpose: Create, move, and display bullets.
Resources: Alien Invasion starter code provided for class.
Date Updated: December 15, 2026
"""

import pygame

class Bullet(pygame.sprite.Sprite):
    """Represent a bullet fired by the ship."""
    
    def __init__(self, ship, screen, settings):
        """Initialize the bullet's size, color, and position."""
        super().__init__()
        self.screen = screen
        self.settings = settings
        self.color = (255, 0, 0)
        self.rect = pygame.Rect(0, 0, settings.bullet_width, settings.bullet_height)
        self.rect.midbottom = ship.rect.midtop

    def update(self):
        """Move the bullet upward."""
        self.rect.y -= self.settings.bullet_speed

    def draw_bullet(self):
        """Draw the bullet on the screen."""
        pygame.draw.rect(self.screen, self.color, self.rect)

