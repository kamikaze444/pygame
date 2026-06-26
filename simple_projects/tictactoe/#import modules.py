import pygame
import sys
import random

# Initialize Pygame
pygame.init()

# Constants
WIDTH, HEIGHT = 800, 600
FPS = 60

# Colors
WHITE = (255, 255, 255)
RED = (255, 0, 0)

# Player
player_size = 50
player_speed = 5
player = pygame.Rect(WIDTH // 2 - player_size // 2, HEIGHT - 2 * player_size, player_size, player_size)

# Enemies
enemy_size = 50
enemy_speed = 5
enemies = []

# Initialize screen
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Mario Kart-like Game")

#keys
keys = pygame.key.get_pressed()
 
# Game loop
clock = pygame.time.Clock()

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        #movement
        if keys[pygame.K_LEFT] and player.x > 0:
            player.x -= player_speed
        if keys[pygame.K_RIGHT] and player.x < WIDTH - player_size:
            player.x += player_speed

    #side blitting

    if player.x < 0:
        player.x =800
    

    # Move enemies
    for enemy in enemies:
        enemy.y += enemy_speed
        if enemy.y > HEIGHT:
            enemies.remove(enemy)
            enemies.append(pygame.Rect(random.randint(0, WIDTH - enemy_size), -enemy_size, enemy_size, enemy_size))

    # Collision detection
    for enemy in enemies:
        if player.colliderect(enemy):
            print("Game Over!")
            pygame.quit()
            sys.exit()

    # Add new enemies
    if random.randint(0, 100) < 5:
        enemies.append(pygame.Rect(random.randint(0, WIDTH - enemy_size), -enemy_size, enemy_size, enemy_size))

    # Draw everything
    screen.fill(WHITE)
    pygame.draw.rect(screen, RED, player)

    for enemy in enemies:
        pygame.draw.rect(screen, RED, enemy)

    pygame.display.flip()

    # Cap the frame rate
    clock.tick(FPS)