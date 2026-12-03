import pygame
from pygame.sprite import Sprite, Group
from pathlib import Path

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
    def __init__(self):
        super().__init__()

        self.image = pygame.Surface((20, 20), pygame.SRCALPHA)
        pygame.draw.circle(self.image, (0, 0, 0), (10, 10), 2)

        self.rect = self.image.get_rect(center=(1200, 450))

    def update(self):
        pass

pygame.init()

hill = Hill()
ant_1 = Ant()

clock = pygame.time.Clock()

running = True
while running:

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.fill((255, 255, 255))

    screen.blit(hill.image, hill.rect)

    screen.blit(ant_1.image, ant_1.rect)

    pygame.display.flip()

    clock.tick(30)