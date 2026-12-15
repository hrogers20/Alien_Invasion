"""
Program: Alien Invasion
Author: Hannah Rogers
Purpose: Create and display the Play button.
Resources: Alien Invasion starter code provided for class.
Date Updated: December 15, 2026
"""

import pygame


class Button:
    """Represent the Play button."""
    
    def __init__(self, screen):
        """Initialize the button's appearance and position."""
        self.screen = screen
        self.width = 200
        self.height = 50
        self.button_color = (0, 135, 0)
        self.text_color = (255, 255, 255)

        self.rect = pygame.Rect(0, 0, self.width, self.height)
        self.rect.center = self.screen.get_rect().center
        self.rect.center = self.screen.get_rect().center
        self.font = pygame.font.SysFont(None, 48)
        self.text_image = self.font.render(
            "Play", True, self.text_color
        )
        self.text_rect = self.text_image.get_rect()
        self.text_rect.center = self.rect.center
    
    def draw_button(self):
        """Draw the button and its text on the screen."""
        pygame.draw.rect(self.screen, self.button_color, self.rect)
        self.screen.blit(self.text_image, self.text_rect)