import pygame
from pygame.sprite import Sprite, Group
from pygame import time
from pathlib import Path
from random import choice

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
    def __init__(self, color=(0, 0, 0)):
        super().__init__()

        # Draw the ant
        self.image = pygame.Surface((20, 20), pygame.SRCALPHA)
        pygame.draw.circle(self.image, color, (10, 10), 2)

        # Get the rect and starting position
        self.rect = self.image.get_rect(center=(900, 450))
        self.state = "START"
        self.initial_move = 300
        self.moves = [40, 50, 70, 100,]
        self.x = float(self.rect.x)
        self.y = float(self.rect.y)
        self.speed = 0.5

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
        ants.add(Ant())
        timer = current_time



    if durin.state == "START":
        durin.start()
    if durin.state == "WANDER":
        durin.wandering(hill)

    for ant in ants:
        if ant.state == "START":
            ant.start()
        if ant.state == "WANDER":
            ant.wandering(hill)




    pygame.display.flip()

    clock.tick(30)

