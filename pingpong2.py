# Игра PING-PONG (PONG)
# Python + Pygame
# Меню старта + звуки + красивый дизайн

"""
УСТАНОВКА:
-----------------
pip install pygame

ФАЙЛЫ:
-----------------
sounds/hit.wav   -> звук удара
sounds/score.wav -> звук гола

УПРАВЛЕНИЕ:
-----------------
Левая ракетка:  W / S
Правая ракетка: ↑ / ↓
ENTER: старт игры
ESC: выход
"""

import pygame
import sys

# ---------------- INIT ----------------
pygame.init()
pygame.mixer.init()

WIDTH, HEIGHT = 900, 500
WIN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("PING PONG")

CLOCK = pygame.time.Clock()
FONT_BIG = pygame.font.SysFont("arial", 64, bold=True)
FONT = pygame.font.SysFont("arial", 32)

# ---------------- COLORS ----------------
BG = (15, 15, 30) 
WHITE = (240, 240, 240)
ACCENT = (0, 200, 255)

# ---------------- SOUNDS ----------------
paddle_hit_sound = pygame.mixer.Sound("sounds/paddle.wav")  # удар о ракетку
wall_hit_sound = pygame.mixer.Sound("sounds/wall.wav")      # удар о стену
score_sound = pygame.mixer.Sound("sounds/score.wav")        # гол

# ---------------- OBJECTS ----------------
BALL_RADIUS = 10
PADDLE_WIDTH = 14
PADDLE_HEIGHT = 90

ball = pygame.Rect(WIDTH//2, HEIGHT//2, BALL_RADIUS*2, BALL_RADIUS*2)

left_paddle = pygame.Rect(40, HEIGHT//2 - PADDLE_HEIGHT//2,
                           PADDLE_WIDTH, PADDLE_HEIGHT)

right_paddle = pygame.Rect(WIDTH-54, HEIGHT//2 - PADDLE_HEIGHT//2,
                            PADDLE_WIDTH, PADDLE_HEIGHT)

ball_speed_x = 6
ball_speed_y = 6
paddle_speed = 7

left_score = 0
right_score = 0

# ---------------- DRAW GAME ----------------
def draw_game():
    WIN.fill(BG)

    pygame.draw.rect(WIN, WHITE, left_paddle, border_radius=6)
    pygame.draw.rect(WIN, WHITE, right_paddle, border_radius=6)
    pygame.draw.ellipse(WIN, ACCENT, ball)
    pygame.draw.aaline(WIN, ACCENT, (WIDTH//2, 0), (WIDTH//2, HEIGHT))

    l_text = FONT.render(str(left_score), True, WHITE)
    r_text = FONT.render(str(right_score), True, WHITE)

    WIN.blit(l_text, (WIDTH//4, 20))
    WIN.blit(r_text, (WIDTH*3//4, 20))

    pygame.display.update()

# ---------------- DRAW MENU ----------------
def draw_menu():
    WIN.fill(BG)

    title = FONT_BIG.render("PING  PONG", True, ACCENT)
    info = FONT.render("Press ENTER to Start", True, WHITE)

    WIN.blit(title, (WIDTH//2 - title.get_width()//2, 160))
    WIN.blit(info, (WIDTH//2 - info.get_width()//2, 260))

    pygame.display.update()

# ---------------- BALL ----------------
def move_ball():
    global ball_speed_x, ball_speed_y, left_score, right_score

    ball.x += ball_speed_x
    ball.y += ball_speed_y

    # --- Стены ---
    if ball.top <= 0:
        ball.top = 0
        ball_speed_y *= -1
        wall_hit_sound.play()

    if ball.bottom >= HEIGHT:
        ball.bottom = HEIGHT
        ball_speed_y *= -1
        wall_hit_sound.play()

    # --- Ракетки ---
    if ball.colliderect(left_paddle) and ball_speed_x < 0:
        ball.left = left_paddle.right
        ball_speed_x *= -1
        paddle_hit_sound.play()

    if ball.colliderect(right_paddle) and ball_speed_x > 0:
        ball.right = right_paddle.left
        ball_speed_x *= -1
        paddle_hit_sound.play()

    # --- Гол ---
    if ball.left <= 0:
        right_score += 1
        score_sound.play()
        reset_ball()

    if ball.right >= WIDTH:
        left_score += 1
        score_sound.play()
        reset_ball()

# ---------------- RESET ----------------
def reset_ball():
    global ball_speed_x
    ball.center = (WIDTH//2, HEIGHT//2)
    ball_speed_x *= -1

# ---------------- PADDLES ----------------
def move_paddles(keys):
    if keys[pygame.K_w] and left_paddle.top > 0:
        left_paddle.y -= paddle_speed
    if keys[pygame.K_s] and left_paddle.bottom < HEIGHT:
        left_paddle.y += paddle_speed

    if keys[pygame.K_UP] and right_paddle.top > 0:
        right_paddle.y -= paddle_speed
    if keys[pygame.K_DOWN] and right_paddle.bottom < HEIGHT:
        right_paddle.y += paddle_speed

# ---------------- MAIN ----------------
def main():
    game_active = False
    running = True

    while running:
        CLOCK.tick(60)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RETURN:
                    game_active = True
                if event.key == pygame.K_ESCAPE:
                    running = False

        if game_active:
            keys = pygame.key.get_pressed()
            move_paddles(keys)
            move_ball()
            draw_game()
        else:
            draw_menu()

    pygame.quit()
    sys.exit()


if __name__ == "__main__":
    main()
