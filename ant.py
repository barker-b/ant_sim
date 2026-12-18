import pygame
from pygame.sprite import Sprite
from random import choice

class Ant(Sprite):
    def __init__(self, color=(0, 0, 0)):
        super().__init__()

        # Draw the ant
        self.image = pygame.Surface((20, 20), pygame.SRCALPHA)
        pygame.draw.circle(self.image, color, (10, 10), 2)

        # Get the rect and starting position
        self.rect = self.image.get_rect(center=(900, 450))
        self.state = "START"
        self.initial_move = 300
        self.moves = [70, 100, 130, 160,]
        self.x = float(self.rect.x)
        self.y = float(self.rect.y)
        self.speed = 0.25

        self.move_list = [
            self.move_right,
            self.move_down,
            self.move_left,
            self.move_up
            
        ]
        self.move_choice = choice(self.move_list)
        self.move_frames = choice(self.moves)


    def wandering(self, hill):
        self.move_choice()

        if self.rect.colliderect(hill.rect):
            pass

        self.move_frames -= 1

        if self.move_frames <= 0:
            self.move_choice = choice(self.move_list)
            self.move_frames = choice(self.moves)

    def move_right(self):
        self.x += self.speed
        self.rect.x = int(self.x)

    def move_down(self):
        self.y += self.speed
        self.rect.y = int(self.y)

    def move_left(self):
        self.x -= self.speed
        self.rect.x = int(self.x)

    def move_up(self):
        self.y -= self.speed
        self.rect.y = int(self.y)

    def start(self):
        self.move_choice()
        self.initial_move -= 1

        if self.initial_move <= 0:
            self.state = "WANDER"