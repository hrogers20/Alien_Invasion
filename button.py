import pygame


class Button:
    def __init__(self, screen):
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
        pygame.draw.rect(self.screen, self.button_color, self.rect)
        self.screen.blit(self.text_image, self.text_rect)