import pygame
from pygame.sprite import Sprite, Group
from pygame import time
from pygame import Vector2
from pathlib import Path
from random import choice
from ant import Ant
from objects import Hill, Food, Counter
from settings import Settings

WIDTH = 1800
HEIGHT = 900

pygame.init()
screen = pygame.display.set_mode(size=[WIDTH, HEIGHT])

settings = Settings()

camera_pos = Vector2(WIDTH // 2, HEIGHT // 2)
zoom = 1.0
dragging = False

def draw_zoomed(surface, image, world_rect):
    scaled_w = max(1, int(world_rect.width * zoom))
    scaled_h = max(1, int(world_rect.height * zoom))

    screen_x = (world_rect.x - camera_pos.x) * zoom + ( WIDTH // 2)
    screen_y = (world_rect.y - camera_pos.y) * zoom + ( HEIGHT // 2)

    if (screen_x + scaled_w < 0 or screen_x > WIDTH or
        screen_y + scaled_h < 0 or screen_y > HEIGHT):
        return

    scaled_img = pygame.transform.scale(image, (scaled_w, scaled_h))
    surface.blit(scaled_img, (screen_x, screen_y))


pygame.font.init()
font = pygame.font.SysFont(None, 36)
start_time = time.get_ticks()
ant_count = 0

hill = Hill(settings)

apple = Food((255, 0, 0), 2500, -300, "Apple", hill, settings)
sandwich = Food((210, 180, 140), 100, 450, "Sandwich", hill, settings)
grape = Food((111, 45, 168), 1350, 675, "Grape", hill, settings)
pizza = Food((255, 140, 0),450, -200, "Pizza", hill, settings)

ants = Group()
foods = Group(apple, sandwich, grape, pizza)
durin = Ant((255, 0, 0), hill, foods, settings)
clock = time.Clock()

counters = []

for i, food in enumerate(foods):
    counter = Counter(food.shape, 1600, 20 + i * 40)
    counters.append((food, counter))


settings.start_time = time.get_ticks()
settings.spawn_timer = time.get_ticks()

print(hill.pos - apple.pos)
print(hill.pos.distance_to(apple.pos))

running = True
while running:

    for event in pygame.event.get():
        if event.type == pygame.QUIT:

            running = False

        elif event.type == pygame.MOUSEWHEEL:
            zoom += event.y * 0.1 * zoom
            
        elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            dragging = True
        elif event.type == pygame.MOUSEBUTTONUP and event.button == 1:
            dragging = False
        elif event.type == pygame.MOUSEMOTION and dragging:
            camera_pos -= Vector2(event.rel) / zoom



    settings.current_time = time.get_ticks()
    settings.elapsed_time = (
        settings.current_time - settings.start_time
    )  / 1000


    durin.update()
    ants.update()

    if settings.current_time - settings.spawn_timer >= settings.spawn_delay:
        ants.add(Ant((0, 255, 0), hill, foods, settings))
        settings.spawn_timer = settings.current_time
        settings.total_ants += 1


    screen.fill((255, 255, 255))

    draw_zoomed(screen, hill.image, hill.rect)
    draw_zoomed(screen, durin.image, durin.rect)


    for food in foods:
        draw_zoomed(screen, food.image, food.rect)
        count_text = font.render(
            f"{food.resources}", True, (0, 0, 0)
        )
        text_rect = count_text.get_rect(center=food.rect.center)
        draw_zoomed(screen, count_text, text_rect)

    for ant in ants:
        draw_zoomed(screen, ant.image, ant.rect)

    timer_text = font.render(f"Time: {settings.elapsed_time:.1f}s", True, (0, 0, 0))
    ant_text = font.render(f"Ants: {settings.total_ants}", True, (0, 0, 0))
    gathering_text = font.render(
        f"Gathering ants: {settings.gathering_ants}", True, (0, 0, 0)
    )
    wandering_text = font.render(
        f"Wandering ants: {settings.wandering_ants}", True, (0, 0, 0)
    )
    resource_text = font.render(f"Recources: {hill.resources}", True, (0, 0, 0))

    for food, counter in counters:
        counter.draw(screen, food.gathering_ants)
    

    screen.blit(timer_text, (20, 20))
    screen.blit(ant_text, (20, 40))
    screen.blit(gathering_text, (20, 60))
    screen.blit(wandering_text, (20, 80))
    screen.blit(resource_text, (850, 20))

    pygame.display.flip()

    clock.tick(60)

