import pygame
from settings import *

def load_assets():
    return {
        "babel": pygame.transform.scale(
            pygame.image.load("Assets/LibraryOfBabel.png").convert_alpha(),
            (query_w, query_h)
        ),
        "player": pygame.transform.scale(
            pygame.image.load("Assets/Chesed.png").convert_alpha(),
            (player_size, player_size)
        ),

        "bg": pygame.transform.scale(
            pygame.image.load("Assets/FuneralBG.png").convert(),
            (WIDTH, HEIGHT)
        ),

        "hitbox": pygame.transform.scale(
            pygame.image.load("Assets/Kalpagi.png").convert_alpha(),
            (player_size, player_size)
        ),

        "door1": pygame.transform.scale(
            pygame.image.load("Assets/HokmaDoor.png").convert_alpha(),
            (door_w, door_h)
        ),
        "door2": pygame.transform.scale(
            pygame.image.load("Assets/AyinDoor.png").convert_alpha(),
            (door_w, door_h)
        ),
    }