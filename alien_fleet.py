
import pygame
from alien import Alien


class AlienFleet:
    def __init__(self, screen, settings):
        self.screen = screen
        self.settings = settings
        self.aliens = pygame.sprite.Group()

    def create_fleet(self):
        for row in range(3):
            for i in range(10):
                alien = Alien(self.screen, self.settings)
                alien.rect.x = 50 + i * 100
                alien.rect.y = 120 + row * 80
                alien.x = float(alien.rect.x)
                self.aliens.add(alien)
    
    def update_fleet(self):
        self.aliens.update()

        for alien in self.aliens:
            if alien.check_edges():
                for a in self.aliens:
                    a.direction *= -1
                    a.rect.y += self.settings.fleet_drop_speed
                break


