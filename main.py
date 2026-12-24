import pygame
from pygame.sprite import Sprite, Group
from pygame import time
from pygame import Vector2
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
        self.pos = Vector2(self.rect.center)

class Food(Sprite):
    def __init__(self):
        super().__init__()

        self.image = pygame.Surface((50, 50), pygame.SRCALPHA)
        pygame.draw.circle(self.image, (255, 0, 0), (25, 25), 25)

        self.rect = self.image.get_rect(center=(1100, 350))
        self.pos = Vector2(self.rect.center)


class Ant(Sprite):
    def __init__(self, color):
        super().__init__()

        self.image = pygame.Surface((20, 20), pygame.SRCALPHA)
        pygame.draw.circle(self.image, color,(10, 10), 2)

        color = (255, 255, 255)
        self.rect = self.image.get_rect(center=(900, 450))
        self.pos = Vector2(self.rect.center)
        self.state = "START"
        self.initial_move = 500
        self.moves = [70, 100, 130, 160]
        self.home_direction = self.pos - hill.pos
        self.home_distance = 0
        self.gather_phase = 0
        self.gather_distance = hill.pos.distance_to(apple.pos)



        self.vectors = [
            (0, -1),
            (1, -1),
            (1, 0),
            (1, 1),
            #(0, 1),
            #(-1, 1),
            #(-1, 0),
            (-1, -1)
        ]
        self.vector_choice = Vector2(choice(self.vectors)).normalize() * 0.25

        self.move_frames = choice(self.moves)

    def update(self):
        if self.state == "START":
            self.start()
        if self.state == "WANDER":
            self.wander()
        if self.state == "GATHER":
            self.gather()
        self.rect.center = (round(self.pos.x), round(self.pos.y))


    def start(self):
        self.pos += self.vector_choice
        self.initial_move -= 1

        if self.initial_move <= 0:
            self.state = "WANDER"
        
    def wander(self):
        if self.rect.colliderect(apple):
            self.home_distance = self.pos.distance_to(hill.pos)
            self.state = "GATHER"
        else:   
            self.pos += self.vector_choice
            self.move_frames -= 1
            if self.move_frames <= 0:
                self.move_frames = choice(self.moves)
                self.vector_choice = Vector2(
                    choice(self.vectors)).normalize() * 0.25

    def gather(self):
        home_direction = hill.pos - self.pos
        food_direction = apple.pos - hill.pos
        hill_direction = hill.pos - apple.pos
        print(home_direction)

        if self.gather_phase == 0:
            self.pos += home_direction.normalize() * .25
            self.home_distance -= .25
            if self.home_distance <= 0:
                self.gather_phase = 1
            
        elif self.gather_phase == 1:
            self.pos += food_direction.normalize() * .25
            self.gather_distance -= .25
            if self.gather_distance <= 0:
                self.gather_phase = 2
                self.gather_distance = hill.pos.distance_to(apple.pos)
            

        elif self.gather_phase == 2:
            self.pos += hill_direction.normalize() * .25
            self.gather_distance -= .25
            if self.gather_distance <= 0:
                self.gather_phase = 1
                self.gather_distance = hill.pos.distance_to(apple.pos)



pygame.init()

spawn_delay = 5000
spawning = True
resources = 0

hill = Hill()
apple = Food()
durin = Ant((255, 0, 0))
ants = Group()
clock = time.Clock()

timer = time.get_ticks()
print(hill.pos - apple.pos)
print(hill.pos.distance_to(apple.pos))

running = True
while running:

    current_time = time.get_ticks()

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.fill((255, 255, 255))

    screen.blit(hill.image, hill.rect)

    screen.blit(apple.image, apple.rect)

    screen.blit(durin.image, durin.rect)

    ants.draw(screen)

    if current_time - timer >= spawn_delay:
        ants.add(Ant((0, 255, 0)))
        timer = current_time

    durin.update()

    ants.update()

    pygame.display.flip()

    clock.tick(60)

