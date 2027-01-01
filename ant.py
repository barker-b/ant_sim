import pygame
from pygame.sprite import Sprite, Group
from pygame import time
from pygame import Vector2
from pathlib import Path
from random import choice
from settings import Settings

class Ant(Sprite):
    gathering_count = 0
    wandering_count = 0

    def __init__(self, color, hill, foods, settings):
        super().__init__()

        self.image = pygame.Surface((20, 20), pygame.SRCALPHA)
        pygame.draw.circle(self.image, color,(10, 10), 5)

        self.settings = settings
        self.hill = hill
        self.foods = foods
        self.rect = self.image.get_rect(center=(self.hill.pos))
        self.pos = Vector2(self.rect.center)
        self.state = "START"
        self.current_food = None
        self.gather_phase = 0
        self.start_move = settings.initial_move


        self.vector_choice = Vector2(
            choice(self.settings.vectors)).normalize()

        self.move_frames = choice(self.settings.moves)

    def update(self):
        if self.state == "START":
            self.start()
        elif self.state == "WANDER":
            self.wander()
        elif self.state == "GATHER":
            self.gather()
        self.rect.center = (round(self.pos.x), round(self.pos.y))


    def start(self):
        self.pos += self.vector_choice * self.settings.ant_speed
        self.start_move -= 1

        if self.start_move <= 0:
            self.state = "WANDER"
            self.settings.wandering_ants += 1
        
    def wander(self):
        for food in self.foods.sprites():
            if self.rect.colliderect(food):
                self.current_food = food
                self.current_food.gathering_ants += 1
                self.state = "GATHER"
                self.settings.gathering_ants += 1
                self.settings.wandering_ants -= 1
                self.image.fill((0, 0, 0, 0))
                pygame.draw.circle(self.image, (0, 0, 255), (10, 10), 5)
                return
               
        self.pos += self.vector_choice * self.settings.ant_speed
        self.move_frames -= 1

        if self.move_frames <= 0:
            self.move_frames = choice(self.settings.moves)
            self.vector_choice = Vector2(
                choice(self.settings.vectors)).normalize()


    def gather(self):
        home_direction = self.hill.pos - self.pos
        food_direction = self.current_food.gather_point - self.hill.pos
        hill_direction = self.hill.pos - self.current_food.pos
        rally_direction = self.current_food.gather_point - self.pos

        if self.current_food.resources > 0:

            # Send ant to rally point
            if self.gather_phase == 0:
                self.pos += rally_direction.normalize() * self.settings.ant_speed
                if self.pos.distance_to(self.current_food.gather_point) <= self.settings.ant_speed:
                    self.pos = self.current_food.gather_point.copy()
                    self.gather_phase = 1
                    self.current_food.resources -= 1

            # Send ant to home
            elif self.gather_phase == 1:
                if self.pos.distance_to(self.hill.pos) <= self.settings.ant_speed:
                    self.pos = self.hill.pos.copy()
                    self.gather_phase = 2
                    self.hill.resources += 1
                else:
                    self.pos += hill_direction.normalize() * self.settings.ant_speed

            # Send ant to food
            elif self.gather_phase == 2:
                if self.pos.distance_to(self.current_food.gather_point) <= self.settings.ant_speed:
                    self.pos = self.current_food.gather_point.copy()
                    self.gather_phase = 1
                    self.current_food.resources -= 1
                else:
                    self.pos += food_direction.normalize() * self.settings.ant_speed
        else:
            self.state = "WANDER"    