import pygame
from pygame.sprite import Sprite, Group
from pygame import time
from pygame import Vector2
from pathlib import Path
from random import choice

class Hill(Sprite):
    def __init__(self):
        super().__init__()

        self.image = pygame.Surface((100, 100), pygame.SRCALPHA)
        pygame.draw.circle(self.image, (0, 0, 0), (50, 50), 50)

        self.rect = self.image.get_rect(center=(900, 450))
        self.pos = Vector2(self.rect.center)

class Food(Sprite):
    def __init__(self, color, x, y, shape):
        super().__init__()

        if shape == "circle":
            self.image = pygame.Surface((50, 50), pygame.SRCALPHA)
            pygame.draw.circle(self.image, color, (25, 25), 25)

        else:
            self.image = pygame.Surface((50, 50), pygame.SRCALPHA)
            pygame.draw.rect(self.image, color, (0, 0, 50, 50))

        self.rect = self.image.get_rect(center=(x, y))
        self.pos = Vector2(self.rect.center)