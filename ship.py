
import pygame


class Ship:
    def __init__(self, screen, settings):
        self.screen = screen
        self.settings = settings
        self.image = pygame.image.load("Assets/images/ship.png").convert_alpha()
        self.image = pygame.transform.scale(self.image, (60, 60))
        self.moving_right = False
        self.moving_left = False

        self.rect = self.image.get_rect()
        self.rect.midbottom = self.screen.get_rect().midbottom


    
    def update(self):
        if self.moving_right and self.rect.right < self.screen.get_rect().right:
            self.rect.x += self.settings.ship_speed

        if self.moving_left and self.rect.left > 0:
            self.rect.x -= self.settings.ship_speed



      
    def draw_ship(self):
        self.screen.blit(self.image, self.rect)

