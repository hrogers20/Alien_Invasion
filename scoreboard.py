
import pygame


class Scoreboard:
    def __init__(self, screen, stats):
        self.screen = screen
        self.stats = stats
        self.font = pygame.font.SysFont(None, 36)
        self.text_color = (30, 30, 30)
        self.ship_image = pygame.image.load(
            "Assets/images/ship.png"
        ).convert_alpha()
        self.ship_image = pygame.transform.scale(
            self.ship_image, (35, 35)
        )

    def draw_scoreboard(self, rapid_fire=False):
        score = self.font.render(
            f"Score: {self.stats.score}", True, self.text_color
        )
        high_score = self.font.render(
            f"High Score: {self.stats.high_score}", True, self.text_color
        )
        max_score = self.font.render(
            f"Max Score: {self.stats.max_score}", True, self.text_color
        )
        level = self.font.render(
            f"Level: {self.stats.level}", True, self.text_color
        )

        self.screen.blit(level, (20, 55))
        for i in range(self.stats.ships_left):
            x = 20 + i * 45
            self.screen.blit(self.ship_image, (x, 15))

        high_rect = high_score.get_rect()
        high_rect.midtop = (self.screen.get_width() // 2, 15)
        self.screen.blit(high_score, high_rect)

        max_rect = max_score.get_rect()
        max_rect.topright = (self.screen.get_width() - 20, 15)
        self.screen.blit(max_score, max_rect)

        score_rect = score.get_rect()
        score_rect.topright = (self.screen.get_width() - 20, 55)
        self.screen.blit(score, score_rect)
        
        if rapid_fire:
            fire_text = "Rapid Fire: ON"
        else:
            fire_text = "Rapid Fire: OFF"

        rapid_fire_display = self.font.render(
            fire_text, True, self.text_color
        )
        self.screen.blit(rapid_fire_display, (20, 90))
