"""
Catch the Gold (Pygame)
Run (terminal inside the project-pygame folder):
    python game.py

Game states: "start" -> SPACE -> "playing" -> (miss 3 coins) -> "game_over" -> SPACE -> "playing"
"""

import random
import pygame

# ---------- Setup ----------
pygame.init()
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Catch the Gold")
clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 36)
big_font = pygame.font.SysFont(None, 80)

# Colours (R, G, B)
BG = (24, 26, 38)
WHITE = (255, 255, 255)
PLAYER_COLOR = (80, 200, 255)
GOLD = (255, 210, 0)
RED = (255, 90, 90)

PLAYER_SPEED = 7
COIN_SPEED = 5


def reset_game():
    """Set every game variable back to its starting value (start and restart)."""
    global player, score, coins, lives, spawn_timer
    player = pygame.Rect(WIDTH // 2 - 25, HEIGHT - 80, 50, 50)
    score = 0
    coins = []
    lives = 3
    spawn_timer = 0


def draw_text(text, the_font, color, center_y):
    """Draw text centred horizontally at height center_y."""
    surface = the_font.render(text, True, color)
    screen.blit(surface, surface.get_rect(center=(WIDTH // 2, center_y)))


reset_game()
state = "start"
running = True

# ---------- Game loop ----------
while running:
    # ===== 1. EVENTS =====
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
            if state in ("start", "game_over"):
                reset_game()
                state = "playing"

    # ===== 2. UPDATE =====
    if state == "playing":
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT]:
            player.x -= PLAYER_SPEED
        if keys[pygame.K_RIGHT]:
            player.x += PLAYER_SPEED
        if keys[pygame.K_UP]:
            player.y -= PLAYER_SPEED
        if keys[pygame.K_DOWN]:
            player.y += PLAYER_SPEED
        player.clamp_ip(screen.get_rect())  # stay inside the window

        # Spawn new falling coins every 45 frames
        spawn_timer += 1
        if spawn_timer >= 45:
            coins.append(pygame.Rect(random.randint(0, WIDTH - 30), -30, 30, 30))
            spawn_timer = 0

        # Move coins and check collisions
        for coin in coins[:]:
            coin.y += COIN_SPEED
            if player.colliderect(coin):
                score += 10
                coins.remove(coin)
            elif coin.top > HEIGHT:
                lives -= 1
                coins.remove(coin)

        # Game-over rule
        if lives <= 0:
            state = "game_over"

    # ===== 3. DRAW =====
    screen.fill(BG)

    if state == "start":
        draw_text("CATCH THE GOLD", big_font, GOLD, 230)
        draw_text("Use Arrow Keys to catch falling gold. Don't miss 3!", font, WHITE, 320)
        draw_text("Press SPACE to start", font, WHITE, 370)

    elif state == "playing":
        pygame.draw.rect(screen, PLAYER_COLOR, player, border_radius=8)
        for coin in coins:
            pygame.draw.rect(screen, GOLD, coin, border_radius=15)
        screen.blit(font.render(f"Score: {score}", True, WHITE), (10, 10))
        screen.blit(font.render(f"Lives: {lives}", True, RED), (WIDTH - 120, 10))

    else:  # game_over
        draw_text("GAME OVER", big_font, RED, 230)
        draw_text(f"Score: {score}", font, WHITE, 320)
        draw_text("Press SPACE to play again", font, WHITE, 370)

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
