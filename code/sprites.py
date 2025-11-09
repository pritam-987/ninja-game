import pygame
from settings import TITLE_SIZE


class Sprite(pygame.sprite.Sprite):
    def __init__(self, pos, surf, group):
        super().__init__(group)
        self.image = pygame.Surface((TITLE_SIZE, TITLE_SIZE))
        self.image.fill("Black")
        self.rect = self.image.get_frect(topleft=pos)
