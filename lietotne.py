import pygame
import random

pygame.init()

screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("PONG BATTLE")
clock = pygame.time.Clock()

font = pygame.font.SysFont("arial", 40, bold=True)

left = pygame.Rect(30, 250, 15, 100)
right = pygame.Rect(755, 250, 15, 100)
ball = pygame.Rect(390, 290, 20, 20)

speed_x = 5
speed_y = 5

score_left = 0
score_right = 0
game_over = False
def reset_ball():
    global speed_x, speed_y
    ball.center = (400, 300)
    speed_x = random.choice([-5, 5])
    speed_y = random.choice([-5, 5])

running = True

while running:

    screen.fill((10, 10, 30))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_r and game_over:
                score_left = 0
                score_right = 0
                game_over = False
                reset_ball()

    keys = pygame.key.get_pressed()
  if not game_over:

        # Spēlētājs 1
        if keys[pygame.K_w] and left.top > 0:
            left.y -= 7
        if keys[pygame.K_s] and left.bottom < 600:
            left.y += 7

        # Spēlētājs 2
        if keys[pygame.K_UP] and right.top > 0:
            right.y -= 7
        if keys[pygame.K_DOWN] and right.bottom < 600:
            right.y += 7

        # Bumbiņas kustība
        ball.x += speed_x
        ball.y += speed_y

        # Atsitiens pret sienām
        if ball.top <= 0 or ball.bottom >= 600:
            speed_y *= -1

        # Atsitiens pret spēlētājiem
        if ball.colliderect(left) and speed_x < 0:
            speed_x *= -1

        if ball.colliderect(right) and speed_x > 0:
            speed_x *= -1

        # Punktu piešķiršana
        if ball.left <= 0:
            score_right += 1
            reset_ball()

        if ball.right >= 800:
            score_left += 1
            reset_ball()

        if score_left >= 5 or score_right >= 5:
            game_over = True
