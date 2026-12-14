
"""
Program: Alien Invasion
Author: Hannah Rogers
Purpose: Defines the alien enemies and their custom zigzag movement.
Resources: Alien Invasion starter code provided for class.
Date Updated: December 13, 2026
"""
  

from pathlib import Path
import pygame


class Alien(pygame.sprite.Sprite):
    """Represents an alien that moves horizontally and zigzags vertically."""
    
    def __init__(self, screen, settings):
        """Initialize the alien's image, position, and movement settings."""
        
        super().__init__()
        self.screen = screen
        self.settings = settings
        self.image = pygame.image.load(
            Path(__file__).resolve().parent / "Assets" / "images" / "enemy_4.png"
        )

        self.image = pygame.transform.scale(self.image, (50, 50))
        self.rect = self.image.get_rect()
        self.rect.x = 50
        self.rect.y = 50
        self.x = float(self.rect.x)
        self.direction = 1
        self.zigzag_direction = 1
        self.zigzag_counter = 0

    def draw_alien(self):
        """Draw the alien on the game screen."""

        self.screen.blit(self.image, self.rect)

    def update(self):
        """Move the alien horizontally while zigzagging up and down."""

        self.x += self.settings.alien_speed * self.direction
        self.rect.x = int(self.x)
        self.zigzag_counter += 1
        self.rect.y += self.zigzag_direction

        if self.zigzag_counter >= self.settings.zigzag_distance:
            self.zigzag_direction *= -1
            self.zigzag_counter = 0
        
    def check_edges(self):
        """Check whether the alien has reached either screen edge."""

        if self.rect.right >= self.settings.screen_width:
            return True
        if self.rect.left <= 0:
            return True
        return False