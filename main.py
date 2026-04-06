import pygame
import random

# Initialize pygame
pygame.init()

# Screen setup
WIDTH, HEIGHT = 600, 400
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Sprite Color Change Event")

# Custom event for changing color
CHANGE_COLOR_EVENT = pygame.USEREVENT + 1
pygame.time.set_timer(CHANGE_COLOR_EVENT, 1000)  # every 1 second

# Sprite class
class Sprite(pygame.sprite.Sprite):
    def __init__(self, x, y, width, height, color):
        super().__init__()
        self.image = pygame.Surface((width, height))
        self.color = color
        self.image.fill(self.color)
        self.rect = self.image.get_rect(topleft=(x, y))

    def change_color(self):
        self.color = [random.randint(0, 255) for _ in range(3)]
        self.image.fill(self.color)

# Create two sprites
sprite1 = Sprite(100, 150, 80, 80, (255, 0, 0))
sprite2 = Sprite(300, 150, 80, 80, (0, 0, 255))

# Group sprites
all_sprites = pygame.sprite.Group(sprite1, sprite2)

# Main loop
running = True
clock = pygame.time.Clock()

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        # Custom event triggers color change
        if event.type == CHANGE_COLOR_EVENT:
            for sprite in all_sprites:
                sprite.change_color()

    # Drawing
    screen.fill((30, 30, 30))
    all_sprites.draw(screen)
    pygame.display.flip()

    clock.tick(60)

pygame.quit()