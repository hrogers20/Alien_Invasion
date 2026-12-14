import pygame

class Alien(pygame.sprite.Sprite):
    def __init__(self, screen, settings):
        super().__init__()
        self.screen = screen
        self.settings = settings
        self.image = pygame.image.load("Assets/images/enemy_4.png").convert_alpha()
        self.image = pygame.transform.scale(self.image, (50, 50))
        self.rect = self.image.get_rect()
        self.rect.x = 50
        self.rect.y = 50
        self.x = float(self.rect.x)
        self.direction = 1
        self.zigzag_direction = 1
        self.zigzag_counter = 0

    def draw_alien(self):
        self.screen.blit(self.image, self.rect)

    def update(self):
        self.x += self.settings.alien_speed * self.direction
        self.rect.x = int(self.x)
        self.zigzag_counter += 1
        self.rect.y += self.zigzag_direction

        if self.zigzag_counter >= self.settings.zigzag_distance:
            self.zigzag_direction *= -1
            self.zigzag_counter = 0
        
    def check_edges(self):
        if self.rect.right >= self.settings.screen_width:
            return True
        if self.rect.left <= 0:
            return True
        return False