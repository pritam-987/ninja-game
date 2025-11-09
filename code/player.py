import pygame
from settings import TITLE_SIZE


class Player(pygame.sprite.Sprite):
    def __init__(self, pos, group, collison_sprites):
        super().__init__(group)
        self.image = pygame.Surface((TITLE_SIZE, TITLE_SIZE))
        self.image.fill("Red")
        self.rect = self.image.get_frect(topleft=pos)
        self.collison_sprites = collison_sprites
        self.direction = pygame.math.Vector2()
        self.speed = 300

    def input(self):
        keys = pygame.key.get_pressed()
        input_vector = pygame.math.Vector2()
        if keys[pygame.K_RIGHT]:
            input_vector.x += 1
        if keys[pygame.K_LEFT]:
            input_vector.x -= 1
        if keys[pygame.K_UP]:
            input_vector.y -= 1
        if keys[pygame.K_DOWN]:
            input_vector.y += 1
        self.direction = input_vector.normalize() if input_vector else input_vector

    def movement(self, dt):
        self.rect.x += self.direction.x * self.speed * dt  # pyright: ignore
        self.collison("h")
        self.rect.y += self.direction.y * self.speed * dt  # pyright: ignore
        self.collison("v")

    def collison(self, axis):
        for sprite in self.collison_sprites:
            if sprite.rect.colliderect(self.rect):
                if axis == "h":
                    if self.rect.left <= sprite.rect.right:  # pyright: ignore
                        self.rect.left = sprite.rect.right  # pyright: ignore
                    elif self.rect.right >= sprite.rect.left:  # pyright: ignore
                        self.rect.right = sprite.rect.left  # pyright: ignore
                # if axis == "v":
                #    if self.rect.top

    def update(self, dt):
        self.input()
        self.movement(dt)
