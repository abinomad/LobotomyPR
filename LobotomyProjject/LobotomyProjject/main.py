import sys
import pygame
from settings import *
from assets_loader import *
from player import *

pygame.init()

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Lobotomy viktorina with specify mini-games")
clock = pygame.time.Clock()

babel_rect = pygame.Rect(query_x, query_y, query_w, query_h)
door_rect1 = pygame.Rect(door_rect1, door_y, door_w, door_h)
door_rect2 = pygame.Rect(door_rect2, door_y, door_w, door_h)
hazards = [door_rect1, door_rect2]

running = True
reload_time = 0.0
reload_duration = 0.5

assets = load_assets()
player = create_player()

while running:
    dt = clock.tick(fps) / 1000.0

    if reload_time > 0:
        reload_time -= dt

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                running = False
            elif event.key == pygame.K_SPACE:
                jump(player)

    if player["HP"] <= 0:
        running = False

    keys = pygame.key.get_pressed()
    update_player(player, keys, dt)

    if reload_time <= 0:
        for hazard in hazards:
            if player["hitbox"].colliderect(hazard):
                damage(player, 10)
                reload_time = reload_duration
                break

    screen.blit(assets["bg"], (0, 0))
    screen.blit(assets["door1"], door_rect1)
    screen.blit(assets["door2"], door_rect2)
    screen.blit(assets["babel"], babel_rect)

    draw_player_hud(screen, player, assets)
    pygame.display.flip()

pygame.quit()
sys.exit()
