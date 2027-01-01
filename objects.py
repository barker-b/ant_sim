import pygame
from pygame.sprite import Sprite, Group
from pygame import time
from pygame import Vector2
from pathlib import Path
from random import choice

class Hill(Sprite):
    def __init__(self, settings):
        super().__init__()

        self.settings = settings
        self.image = pygame.Surface((100, 100), pygame.SRCALPHA)
        pygame.draw.circle(self.image, (0, 0, 0), (50, 50), 50)

        self.rect = self.image.get_rect(center=(900, 450))
        self.pos = Vector2(self.rect.center)
        self.resources = settings.hill_resources

class Food(Sprite):
    def __init__(self, color, x, y, shape, hill, settings):
        super().__init__()

        self.settings = settings
        self.shape = shape

        if shape == "Apple":
            self.image = pygame.Surface((50, 50), pygame.SRCALPHA)
            pygame.draw.circle(self.image, color, (25, 25), 25)

        elif shape == "Grape":
            self.image = pygame.Surface((50, 50), pygame.SRCALPHA)
            pygame.draw.circle(self.image, color, (25, 25), 25)

        elif shape == "Sandwich":
            self.image = pygame.Surface((50, 50), pygame.SRCALPHA)
            pygame.draw.rect(self.image, color, (0, 0, 50, 50))

        elif shape == "Pizza":
            self.image = pygame.Surface ((50, 50), pygame.SRCALPHA)
            pygame.draw.polygon(
                self.image, color, [(10,0), (40, 0), (25, 50)]
            )

        self.rect = self.image.get_rect(center=(x, y))
        self.pos = Vector2(self.rect.center)
        direction = (hill.pos - self.pos).normalize()
        self.gather_point = self.pos + direction * 25
        self.gathering_ants = 0
        self.resources = settings.resources 

class Counter:
    def __init__(self, label, x, y):
        self.label = label
        self.x = x
        self.y = y
        self.font = pygame.font.SysFont(None, 36)

    def draw(self, surface, value):
        text = self.font.render(
            f"{self.label}: {value}", True, (0, 0, 0)
        )
        surface.blit(text, (self.x, self.y))