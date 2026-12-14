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
