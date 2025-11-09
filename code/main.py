from os.path import join

import pygame
from level import Level
from pytmx.util_pygame import load_pygame  # noqa: F401 # pyright: ignore


class Game:
    def __init__(self):
        self.display = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)
        self.caption = pygame.display.set_caption("platformer")
        self.clock = pygame.time.Clock()
        self.maps = {0: load_pygame(join("..", "data", "levels", "omni.tmx"))}
        self.level = Level(self.maps[0])

    def run(self):
        run = True
        while run:
            self.dt = self.clock.tick() / 1000
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    run = False
            self.level.run(self.dt)
            pygame.display.update()


game = Game()

if __name__ == "__main__":
    game.run()
