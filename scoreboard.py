
import pygame


class Scoreboard:
    def __init__(self, screen, stats):
        self.screen = screen
        self.stats = stats
        self.font = pygame.font.SysFont(None, 36)
        self.text_color = (30, 30, 30)

    def draw_scoreboard(self):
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
        lives = self.font.render(
            f"Lives: {self.stats.ships_left}", True, self.text_color
        )

        self.screen.blit(lives, (20, 15))
        self.screen.blit(level, (20, 55))

        high_rect = high_score.get_rect()
        high_rect.midtop = (self.screen.get_width() // 2, 15)
        self.screen.blit(high_score, high_rect)

        max_rect = max_score.get_rect()
        max_rect.topright = (self.screen.get_width() - 20, 15)
        self.screen.blit(max_score, max_rect)

        score_rect = score.get_rect()
        score_rect.topright = (self.screen.get_width() - 20, 55)
        self.screen.blit(score, score_rect)
