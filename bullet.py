import pygame

class Bullet(pygame.sprite.Sprite):
    def __init__(self, ship, screen, settings):
        super().__init__()
        self.screen = screen
        self.settings = settings
        self.color = (255, 0, 0)
        self.rect = pygame.Rect(0, 0, settings.bullet_width, settings.bullet_height)
        self.rect.midbottom = ship.rect.midtop

    def update(self):
        self.rect.y -= self.settings.bullet_speed

    def draw_bullet(self):
        pygame.draw.rect(self.screen, self.color, self.rect)

