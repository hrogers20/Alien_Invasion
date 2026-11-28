import pygame

class Alien(pygame.sprite.Sprite):
    def __init__(self, screen):
        super().__init__()
        self.screen = screen
        self.image = pygame.image.load("Assets/images/enemy_4.png").convert_alpha()
        self.image = pygame.transform.scale(self.image, (50, 50))
        self.rect = self.image.get_rect()
        self.rect.x = 50
        self.rect.y = 50
        self.x = float(self.rect.x)

    def draw_alien(self):
        self.screen.blit(self.image, self.rect)
