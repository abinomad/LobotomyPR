import pygame
from settings import *


def create_player():
    return {
        "vel_y": 0.0,
        "pos": pygame.Vector2(WIDTH // 2, HEIGHT // 2),
        "rect": pygame.Rect(0, 0, player_size, player_size),
        "hitbox": pygame.Rect(0, 0, player_size, player_size),
        "HP": base_stat,
        "SP": float(base_stat),
    }

def damage(p_state, ouch):
    p_state["HP"] = max(0, p_state["HP"] - ouch)

def jump(p_state):
    if p_state["pos"].y >= HEIGHT // player_size:
        p_state["vel_y"] = -jump_power

def update_player(p_state, keys, dt):
    move_x = (keys[pygame.K_d] or keys[pygame.K_RIGHT]) - (keys[pygame.K_a] or keys[pygame.K_LEFT])

    is_sprinting = (keys[pygame.K_LSHIFT] and move_x != 0 and p_state["SP"] > 0)

    if is_sprinting:
        current_speed = base_speed * 1.25
        p_state["SP"] = max(0.0, p_state["SP"] - - 30.0 * dt)
    else:
        current_speed = base_speed
        p_state["SP"] = min(float(base_stat), p_state["SP"] + 15.0 * dt)

    p_state["pos"].x += move_x * current_speed * dt
    p_state["vel_y"] += gravity * dt
    p_state["pos"].y += p_state["vel_y"] * dt

    if p_state["pos"].y >= HEIGHT - player_size:
        p_state["pos"].y = HEIGHT - player_size
        p_state["vel_y"] = 0.0

    p_state["pos"].x = max(0, min(WIDTH - player_size, p_state["pos"].x))
    p_state["rect"].topleft = (int(p_state["pos"].x), int(p_state["pos"].y))
    p_state["hitbox"].topleft = p_state["rect"].topleft

def draw_player_hud(screen, p_state, assets):
    screen.blit(assets["player"], p_state["rect"])
    screen.blit(assets["hitbox"], p_state["hitbox"])

    bar_width = 150
    bar_height = 14

    hp_ratio = p_state["HP"] / base_stat
    pygame.draw.rect(screen, (80, 0, 0), (20, 20, bar_width, bar_height))
    pygame.draw.rect(screen, (220, 30, 30), (20, 20, int(bar_width * hp_ratio), bar_height))

    sp_ratio = p_state["SP"] / base_stat
    pygame.draw.rect(screen, (0, 40, 80), (20, 40, bar_width, bar_height))
    pygame.draw.rect(screen, (30, 150, 255), (20, 40, int(bar_width * sp_ratio), bar_height))