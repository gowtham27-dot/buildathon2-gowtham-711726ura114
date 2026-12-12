
import pygame
import random
import sys

pygame.init()

# SCREEN
WIDTH = 600
HEIGHT = 700

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("SPACE SHOOTER")

clock = pygame.time.Clock()

# COLORS
WHITE = (255, 255, 255)
BLACK = (10, 10, 30)
BLUE = (0, 150, 255)
RED = (255, 50, 50)
YELLOW = (255, 220, 0)
GREEN = (0, 255, 100)
GRAY = (100, 100, 120)

# FONTS
font = pygame.font.Font(None, 32)
big_font = pygame.font.Font(None, 65)

# BUTTONS
pause_button = pygame.Rect(440, 10, 145, 40)
restart_button = pygame.Rect(440, 55, 145, 40)

# GAME VARIABLES
player = pygame.Rect(275, 600, 50, 50)

player_speed = 6
bullet_speed = 10
enemy_speed = 3

bullets = []
enemies = []

score = 0
lives = 5

paused = False
game_over = False

enemy_timer = 0
shoot_timer = 0
damage_timer = 0

# RESTART FUNCTION
def restart_game():

    global player, bullets, enemies
    global score, lives, paused, game_over
    global enemy_timer, shoot_timer, damage_timer

    player = pygame.Rect(275, 600, 50, 50)

    bullets = []
    enemies = []

    score = 0
    lives = 5

    paused = False
    game_over = False

    enemy_timer = 0
    shoot_timer = 0
    damage_timer = 0


# DRAW BUTTON
def draw_button(rect, text):

    pygame.draw.rect(screen, BLUE, rect, border_radius=8)

    label = font.render(text, True, WHITE)

    screen.blit(
        label,
        (
            rect.centerx - label.get_width() // 2,
            rect.centery - label.get_height() // 2
        )
    )


# MAIN GAME LOOP
running = True

while running:

    dt = clock.tick(60)
    mouse_pos = pygame.mouse.get_pos()

    # EVENTS
    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:

            if event.key == pygame.K_ESCAPE:
                running = False

            if event.key == pygame.K_p and not game_over:
                paused = not paused

            if event.key == pygame.K_r:
                restart_game()

        if event.type == pygame.MOUSEBUTTONDOWN:

            if event.button == 1:

                if restart_button.collidepoint(mouse_pos):
                    restart_game()

                elif pause_button.collidepoint(mouse_pos):
                    if not game_over:
                        paused = not paused

    # GAME UPDATE
    if not paused and not game_over:

        keys = pygame.key.get_pressed()

        # PLAYER MOVEMENT
        if keys[pygame.K_LEFT]:
            player.x -= player_speed

        if keys[pygame.K_RIGHT]:
            player.x += player_speed

        if keys[pygame.K_UP]:
            player.y -= player_speed

        if keys[pygame.K_DOWN]:
            player.y += player_speed

        # KEEP PLAYER INSIDE SCREEN
        player.clamp_ip(screen.get_rect())

        # CONTINUOUS SHOOTING
        shoot_timer += dt

        if keys[pygame.K_SPACE] and shoot_timer >= 180:

            bullet = pygame.Rect(
                player.centerx - 3,
                player.top,
                6,
                18
            )

            bullets.append(bullet)
            shoot_timer = 0

        # CREATE ENEMIES
        enemy_timer += dt

        if enemy_timer >= 800:

            enemy = pygame.Rect(
                random.randint(0, WIDTH - 40),
                -40,
                40,
                40
            )

            enemies.append(enemy)
            enemy_timer = 0

        # MOVE BULLETS
        for bullet in bullets[:]:

            bullet.y -= bullet_speed

            if bullet.bottom < 0:
                bullets.remove(bullet)

        # MOVE ENEMIES
        for enemy in enemies[:]:

            enemy.y += enemy_speed

            if enemy.top > HEIGHT:

                enemies.remove(enemy)
                lives -= 1

        # BULLET AND ENEMY COLLISION
        for bullet in bullets[:]:

            for enemy in enemies[:]:

                if bullet.colliderect(enemy):

                    bullets.remove(bullet)
                    enemies.remove(enemy)

                    score += 10
                    break

        # PLAYER AND ENEMY COLLISION
        damage_timer = max(0, damage_timer - dt)

        if damage_timer == 0:

            for enemy in enemies[:]:

                if player.colliderect(enemy):

                    enemies.remove(enemy)
                    lives -= 1
                    damage_timer = 1000
                    break

        # GAME OVER CHECK
        if lives <= 0:
            lives = 0
            game_over = True

    # DRAW BACKGROUND
    screen.fill(BLACK)

    # STARS
    for i in range(40):

        x = (i * 73) % WIDTH
        y = (i * 97 + pygame.time.get_ticks() // 30) % HEIGHT

        pygame.draw.circle(
            screen,
            WHITE,
            (x, y),
            2
        )

    # DRAW PLAYER
    pygame.draw.polygon(
        screen,
        BLUE,
        [
            (player.centerx, player.top),
            (player.left, player.bottom),
            (player.centerx, player.bottom - 12),
            (player.right, player.bottom)
        ]
    )

    # DRAW BULLETS
    for bullet in bullets:

        pygame.draw.rect(
            screen,
            YELLOW,
            bullet,
            border_radius=3
        )

    # DRAW ENEMIES
    for enemy in enemies:

        pygame.draw.rect(
            screen,
            RED,
            enemy,
            border_radius=8
        )

    # SCORE
    score_text = font.render(
        f"Score: {score}",
        True,
        WHITE
    )

    screen.blit(score_text, (10, 10))

    # LIVES
    lives_text = font.render(
        f"Lives: {lives} / 5",
        True,
        GREEN
    )

    screen.blit(lives_text, (10, 50))

    # BUTTONS
    draw_button(
        pause_button,
        "Resume" if paused else "Pause"
    )

    draw_button(
        restart_button,
        "Restart"
    )

    # PAUSE SCREEN
    if paused and not game_over:

        overlay = pygame.Surface(
            (WIDTH, HEIGHT),
            pygame.SRCALPHA
        )

        overlay.fill((0, 0, 0, 180))
        screen.blit(overlay, (0, 0))

        pause_text = big_font.render(
            "GAME PAUSED",
            True,
            YELLOW
        )

        screen.blit(
            pause_text,
            (
                WIDTH // 2 - pause_text.get_width() // 2,
                HEIGHT // 2 - 40
            )
        )

        resume_text = font.render(
            "Press P or Resume",
            True,
            WHITE
        )

        screen.blit(
            resume_text,
            (
                WIDTH // 2 - resume_text.get_width() // 2,
                HEIGHT // 2 + 30
            )
        )

        draw_button(pause_button, "Resume")

    # GAME OVER SCREEN
    if game_over:

        overlay = pygame.Surface(
            (WIDTH, HEIGHT),
            pygame.SRCALPHA
        )

        overlay.fill((0, 0, 0, 190))
        screen.blit(overlay, (0, 0))

        title = big_font.render(
            "GAME OVER",
            True,
            RED
        )

        final_score = font.render(
            f"Final Score: {score}",
            True,
            WHITE
        )

        restart_text = font.render(
            "Press R or Restart",
            True,
            YELLOW
        )

        screen.blit(
            title,
            (
                WIDTH // 2 - title.get_width() // 2,
                HEIGHT // 2 - 90
            )
        )

        screen.blit(
            final_score,
            (
                WIDTH // 2 - final_score.get_width() // 2,
                HEIGHT // 2
            )
        )

        screen.blit(
            restart_text,
            (
                WIDTH // 2 - restart_text.get_width() // 2,
                HEIGHT // 2 + 55
            )
        )

        draw_button(restart_button, "Restart")

    pygame.display.update()

pygame.quit()
sys.exit()
