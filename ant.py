import pygame
from pygame.sprite import Sprite, Group
from pygame import time
from pygame import Vector2
from pathlib import Path
from random import choice

class Ant(Sprite):
    gathering_count = 0
    wandering_count = 0

    def __init__(self, color, hill, foods):
        super().__init__()

        self.image = pygame.Surface((20, 20), pygame.SRCALPHA)
        pygame.draw.circle(self.image, color,(10, 10), 2)

        self.hill = hill
        self.foods = foods
        self.rect = self.image.get_rect(center=(900, 450))
        self.pos = Vector2(self.rect.center)
        self.initial_move = 500
        self.moves = [70, 100, 130, 160]
        self.state = "START"
        self.home_direction = self.pos - self.hill.pos
        self.current_food = None
        self.home_distance = 0
        self.gather_phase = 0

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
        elif self.state == "WANDER":
            self.wander()
        elif self.state == "GATHER":
            self.gather()
        self.rect.center = (round(self.pos.x), round(self.pos.y))


    def start(self):
        self.pos += self.vector_choice
        self.initial_move -= 1

        if self.initial_move <= 0:
            self.state = "WANDER"
            Ant.wandering_count += 1
        
    def wander(self):
        for food in self.foods.sprites():
            if self.rect.colliderect(food):
                self.home_distance = self.pos.distance_to(self.hill.pos)
                self.current_food = food
                self.gather_distance = self.hill.pos.distance_to(self.current_food.pos)
                self.state = "GATHER"
                Ant.gathering_count += 1
                Ant.wandering_count -= 1
                self.image.fill((0, 0, 0, 0))
                pygame.draw.circle(self.image, (0, 0, 255), (10, 10), 2)
                return
               
        self.pos += self.vector_choice
        self.move_frames -= 1

        if self.move_frames <= 0:
            self.move_frames = choice(self.moves)
            self.vector_choice = Vector2(
                choice(self.vectors)).normalize() * 0.25

    def go_to_rally(self):
        pass
        

    def gather(self):
        # Phase 1: send the ant to home center, go to 2
        # Phase 2: home to food, go to 3
        # Phase 3: food to home, return to 2

        home_direction = self.hill.pos - self.pos
        food_direction = self.current_food.pos - self.hill.pos
        hill_direction = self.hill.pos - self.current_food.pos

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
                self.gather_distance = self.hill.pos.distance_to(self.current_food.pos)
            

        elif self.gather_phase == 2:
            self.pos += hill_direction.normalize() * .25
            self.gather_distance -= .25
            if self.gather_distance <= 0:
                self.gather_phase = 1
                self.gather_distance = self.hill.pos.distance_to(self.current_food.pos)