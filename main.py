import pygame
from pygame.sprite import Sprite, Group
from pygame import time
from pygame import Vector2
from pathlib import Path
from random import choice
from test import Ant2

WIDTH = 1800
HEIGHT = 900

screen = pygame.display.set_mode(size=[WIDTH, HEIGHT])

class Hill(Sprite):
    def __init__(self):
        super().__init__()

        self.image = pygame.Surface((100, 100), pygame.SRCALPHA)
        pygame.draw.circle(self.image, (0, 0, 0), (50, 50), 50)

        self.rect = self.image.get_rect(center=(900, 450))


class Ant(Sprite):
    def __init__(self, color):
        super().__init__()

        self.image = pygame.Surface((20, 20), pygame.SRCALPHA)
        pygame.draw.circle(self.image, color,(10, 10), 2)

        color = (255, 255, 255)
        self.rect = self.image.get_rect(center=(900, 450))
        self.state = "START"
        self.initial_move = 1000
        self.moves = [70, 100, 130, 160]


        self.pos = Vector2(self.rect.center)
        self.vectors = [
            (0, -1),
            (1, -1),
            (1, 0),
            (1, 1),
            (0, 1),
            (-1, 1),
            (-1, 0),
            (-1, -1)
        ]
        self.vector_choice = Vector2(choice(self.vectors)).normalize() * 0.25

        self.move_frames = choice(self.moves)

    def update(self):
        if self.state == "START":
            self.start()
        if self.state == "WANDER":
            self.wander()

    def start(self):
        self.pos += self.vector_choice
        self.rect.center = (round(self.pos.x), round(self.pos.y))
        self.initial_move -= 1

        if self.initial_move <= 0:
            self.state = "WANDER"
        

    def wander(self):
        self.pos += self.vector_choice
        self.rect.center = (round(self.pos.x), round(self.pos.y))
        self.move_frames -= 1
        if self.move_frames <= 0:
            self.move_frames = choice(self.moves)
            self.vector_choice = Vector2(choice(self.vectors)).normalize() * 0.25


pygame.init()


hill = Hill()
durin = Ant((255, 0, 0))
ants = Group()

timer = time.get_ticks()
spawn_delay = 5000
clock = time.Clock()

running = True
while running:

    current_time = time.get_ticks()

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.fill((255, 255, 255))

    screen.blit(hill.image, hill.rect)

    screen.blit(durin.image, durin.rect)

    ants.draw(screen)

    if current_time - timer >= spawn_delay:
        ants.add(Ant((0, 0, 0)))
        timer = current_time

    durin.update()

    ants.update()

    pygame.display.flip()

    clock.tick(60)

