import pygame
from pygame.sprite import Sprite, Group
from pygame import time
from pygame import Vector2
from pathlib import Path
from random import choice
from ant import Ant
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


class Vant(Sprite):
    def __init__(self, color=(0, 0, 255)):
        super().__init__()

        # Draw the ant
        self.image = pygame.Surface((20, 20), pygame.SRCALPHA)
        pygame.draw.circle(self.image, color, (10, 10), 2)

        # Get the rect and starting position
        self.rect = self.image.get_rect(center=(900, 450))  
        self.state = "START"
        self.initial_move = 300
        self.mag = [40, 50, 70, 100]

        self.pos = Vector2(self.rect.center)
        self.move_list = [
            self.up_left,
            self.up_right,
            self.down_left,
            self.down_right
        ]
        self.move_choice = choice(self.move_list)
        self.move_frames = choice(self.mag)


    def wandering(self):
        self.move_choice()

        self.move_frames -= 1
        
        if self.move_frames <= 0:

            self.move_choice = choice(self.move_list)
            self.move_frames = choice(self.mag)



    def up_right(self):
        self.vel = Vector2(1, -1).normalize() * 0.25
        self.pos += self.vel
        self.rect.center = (round(self.pos.x), round(self.pos.y))

    def up_left(self):
        self.vel = Vector2(-1, -1).normalize() * 0.25
        self.pos += self.vel
        self.rect.center = (round(self.pos.x), round(self.pos.y))

    def down_right(self):
        self.vel = Vector2(1, 1).normalize() * 0.25
        self.pos += self.vel
        self.rect.center = (round(self.pos.x), round(self.pos.y))        

    def down_left(self):
        self.vel = Vector2(-1, 1).normalize() * 0.25
        self.pos += self.vel
        self.rect.center = (round(self.pos.x), round(self.pos.y))


pygame.init()


hill = Hill()
durin = Ant((255, 0, 0))
ants = Group()
v_ant = Vant()
vector_ants = Group()
test_ants = Group()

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

    screen.blit(v_ant.image, v_ant.rect)
    v_ant.up_right()


    vector_ants.draw(screen)
    test_ants.draw(screen)



    if current_time - timer >= spawn_delay:
        ants.add(Ant())
        vector_ants.add(Vant())
        test_ants.add(Ant2())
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

    for vectorant in vector_ants:
        vectorant.wandering()

    for ant in test_ants:
        ant.update()




    pygame.display.flip()

    clock.tick(60)

