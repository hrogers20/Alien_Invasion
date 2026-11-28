import sys
import pygame
from ship import Ship
from bullet import Bullet
from alien import Alien
from game_stats import GameStats
from settings import Settings


if __name__ == '__main__':
    pygame.init()
    settings = Settings()
    laser_sound = pygame.mixer.Sound("Assets/sound/laser.mp3")
    screen = pygame.display.set_mode((settings.screen_width, settings.screen_height))
    pygame.display.set_caption("Alien Invasion")
    bg_color = settings.bg_color
    ship = Ship(screen)
    stats = GameStats()
    bullets = pygame.sprite.Group()
    aliens = pygame.sprite.Group()

    for row in range(3):
        for i in range(10):
            alien = Alien(screen, settings)
            alien.rect.x = 50 + i * 100
            alien.rect.y = 50 + row * 80
            alien.x = float(alien.rect.x)
            aliens.add(alien)

    while True:
        screen.fill(bg_color)
        ship.update()
        ship.draw_ship()
        aliens.update()
        for alien in aliens:
            if alien.rect.right >= settings.screen_width or alien.rect.left <= 0:
                for a in aliens:
                    a.direction *= -1
                    a.rect.y += settings.fleet_drop_speed
                break

        for alien in aliens:
            alien.draw_alien()
        
        bullets.update()
        pygame.sprite.groupcollide(bullets, aliens, True, True)
        if len(aliens) == 0:
            bullets.empty()

            for row in range(3):
                for i in range(10):
                    alien = Alien(screen, settings)
                    alien.rect.x = 50 + i * 100
                    alien.rect.y = 50 + row * 80
                    alien.x = float(alien.rect.x)
                    aliens.add(alien)
        
        for alien in aliens:
            if (ship.rect.colliderect(alien.rect)
                    or alien.rect.bottom >= settings.screen_height):
                stats.ships_left -= 1
                print("Lives left:", stats.ships_left)

                if stats.ships_left == 0:
                    pygame.quit()
                    sys.exit()

                ship.rect.midbottom = screen.get_rect().midbottom
                bullets.empty()
                aliens.empty()

                for row in range(3):
                    for i in range(10):
                        alien = Alien(screen, settings)
                        alien.rect.x = 50 + i * 100
                        alien.rect.y = 50 + row * 80
                        alien.x = float(alien.rect.x)
                        aliens.add(alien)

                break

        for bullet in bullets.copy():
            if bullet.rect.bottom < 0:
                bullets.remove(bullet)


        for bullet in bullets:
            bullet.draw_bullet()

        pygame.display.flip()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RIGHT:
                    ship.moving_right = True
                elif event.key == pygame.K_LEFT:
                    ship.moving_left = True 
                elif event.key == pygame.K_SPACE:
                    bullets.add(Bullet(ship, screen))
                    laser_sound.play()




            elif event.type == pygame.KEYUP:
                if event.key == pygame.K_RIGHT:
                    ship.moving_right = False                
                elif event.key == pygame.K_LEFT:
                    ship.moving_left = False




       