import pygame
from pygame.sprite import Sprite, Group
from pygame import time
from pygame import Vector2
from pathlib import Path
from random import choice
from ant import Ant
from objects import Hill, Food

WIDTH = 1800
HEIGHT = 900

pygame.init()
screen = pygame.display.set_mode(size=[WIDTH, HEIGHT])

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
ants = Group()
foods = Group(apple, sandwich, grape)
durin = Ant((255, 0, 0), hill, foods)
clock = time.Clock()

timer = time.get_ticks()
print(hill.pos - apple.pos)
print(hill.pos.distance_to(apple.pos))

running = True
while running:

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False


    current_time = time.get_ticks()
    elapsed_time = (time.get_ticks() - start_time)  / 1000

    durin.update()
    ants.update()

    if current_time - timer >= spawn_delay:
        ants.add(Ant((0, 255, 0), hill, foods))
        timer = current_time
        ant_count += 1

    timer_text = font.render(f"Time: {elapsed_time:.1f}s", True, (0, 0, 0))

    ant_text = font.render(f"Ants: {ant_count}", True, (0, 0, 0))

    gathering_text = font.render(
        f"Gathering ants: {Ant.gathering_count}", True, (0, 0, 0)
    )

    wandering_text = font.render(
        f"Wandering ants: {Ant.wandering_count}", True, (0, 0, 0)
    )

    screen.fill((255, 255, 255))

    screen.blit(hill.image, hill.rect)
    screen.blit(durin.image, durin.rect)
    foods.draw(screen)
    ants.draw(screen)

    screen.blit(timer_text, (20, 20))
    screen.blit(ant_text, (20, 40))
    screen.blit(gathering_text, (20, 60))
    screen.blit(wandering_text, (20, 80))

    pygame.display.flip()

    clock.tick(60)

