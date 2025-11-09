import pygame
from player import Player  # pyright: ignore
from settings import TITLE_SIZE
from sprites import Sprite  # pyright: ignore


class Level:
    def __init__(self, map):
        self.display = pygame.display.get_surface()
        self.all_sprite = pygame.sprite.Group()
        self.collison_sprite = pygame.sprite.Group()
        self.setup(map)

    def setup(self, map):
        for x, y, surf in map.get_layer_by_name("Terrain").tiles():
            Sprite(
                (x * TITLE_SIZE, y * TITLE_SIZE),
                surf,
                [self.all_sprite, self.collison_sprite],
            )

        for obj in map.get_layer_by_name("Objects"):
            if obj.name == "player":
                Player((obj.x, obj.y), self.all_sprite, self.collison_sprite)

    def run(self, dt):
        self.display.fill("grey")  # pyright: ignore
        self.all_sprite.draw(self.display)  # pyright: ignore
        self.all_sprite.update(dt)
