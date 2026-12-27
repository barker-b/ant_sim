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


class Ant(Sprite):
    gathering_count = 0
    wandering_count = 0

    def __init__(self, color):
        super().__init__()

        self.image = pygame.Surface((20, 20), pygame.SRCALPHA)
        pygame.draw.circle(self.image, color,(10, 10), 2)

        self.rect = self.image.get_rect(center=(900, 450))
        self.pos = Vector2(self.rect.center)
        self.initial_move = 500
        self.moves = [70, 100, 130, 160]
        self.state = "START"
        self.home_direction = self.pos - hill.pos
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
        for food in foods.sprites():
            if self.rect.colliderect(food):
                self.home_distance = self.pos.distance_to(hill.pos)
                self.current_food = food
                self.gather_distance = hill.pos.distance_to(self.current_food.pos)
                self.state = "GATHER"
                Ant.gathering_count += 1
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

        home_direction = hill.pos - self.pos
        food_direction = self.current_food.pos - hill.pos
        hill_direction = hill.pos - self.current_food.pos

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
                self.gather_distance = hill.pos.distance_to(self.current_food.pos)
            

        elif self.gather_phase == 2:
            self.pos += hill_direction.normalize() * .25
            self.gather_distance -= .25
            if self.gather_distance <= 0:
                self.gather_phase = 1
                self.gather_distance = hill.pos.distance_to(self.current_food.pos)



pygame.init()

spawn_delay = 5000
spawning = True
resources = 0

pygame.font.init()
font = pygame.font.SysFont(None, 36)
start_time = time.get_ticks()
ant_count = 0



hill = Hill()
apple = Food((255, 0, 0), 1350, 225, "circle")
sandwich = Food((210, 180, 140), 450, 450, "square")
grape = Food((111, 45, 168), 900, 550, "circle")
durin = Ant((255, 0, 0))
ants = Group()
foods = Group()
foods.add(apple, sandwich, grape)
clock = time.Clock()

timer = time.get_ticks()
print(hill.pos - apple.pos)
print(hill.pos.distance_to(apple.pos))

running = True
while running:

    screen.fill((255, 255, 255))

    current_time = time.get_ticks()
    elapsed_time = (time.get_ticks() - start_time)  / 1000

    timer_text = font.render(f"Time: {elapsed_time:.1f}s", True, (0, 0, 0))
    ant_text = font.render(f"Ants: {ant_count}", True, (0 , 0, 0))
    gathering_text = font.render(f"Gathering ants: {Ant.gathering_count}",
                                 True,
                                 (0, 0, 0)
                                 )

    wandering_text = font.render(f"Wandering ants: {Ant.wandering_count}",
                                 True, 
                                 (0, 0, 0)
                                 )

    screen.blit(timer_text, (20, 20))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False


    screen.blit(hill.image, hill.rect)
    screen.blit(durin.image, durin.rect)
    foods.draw(screen)
    ants.draw(screen)

    if current_time - timer >= spawn_delay:
        ants.add(Ant((0, 255, 0)))
        timer = current_time
        ant_count += 1

    screen.blit(ant_text, (20, 40))
    screen.blit(gathering_text, (20, 60))
    screen.blit(wandering_text, (20, 80))


    durin.update()

    ants.update()

    pygame.display.flip()

    clock.tick(60)

