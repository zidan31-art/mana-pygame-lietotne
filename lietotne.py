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
