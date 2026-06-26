import sys
import pygame
import os

pygame.init()

screen = pygame.display.set_mode((1000,500))
pygame.display.set_caption("my game")
clock = pygame.time.Clock()

#Hhow to do the font
#test_font = pygame.font.Font(font type, font size)
#Font_surface = test_font.render(text, Anti Aliusing, colour)


test_font = pygame.font.Font('runner/final/font/Pixeltype.ttf', 50) 
Font_surface = test_font.render('RUN!', True, 'Black')

# For the 100 is width and the 200 is height
#test_of_surface = pygame.image.load('pp_learning/graphics/ground.png')
#Better for pygame when importing pictures is to do .convert() to ru faster adn if image backgorund of character appears add _alpha
ground_image = pygame.image.load('runner/final/graphics/ground.png').convert()
sky_image = pygame.image.load('runner/final/graphics/sky.png').convert()
Snail_image = pygame.image.load('runner/final/graphics/snail/cannon_1.png').convert_alpha()
snail_x_pos = 700



#so that it toiches the ground
player_surf = pygame.image.load('runner/final/graphics/Player/player_walk_1.png').convert_alpha()
player_rect = player_surf.get_rect(midbottom = (200,350))

player_surf = pygame.image.load('runner/final/graphics/Player/player_walk_1.png').convert_alpha()
player_rect = player_surf.get_rect(midbottom = (100,350))

# so the display closes
run = True
while run:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False
    screen.blit(ground_image,(0,350))
    screen.blit(sky_image,(0,0))
    screen.blit(Font_surface, (450,50))
    snail_x_pos -= 5
    if snail_x_pos < -100:
         snail_x_pos = 1000
    screen.blit(Snail_image,(snail_x_pos,320))
    screen.blit(player_surf, player_rect)
    
    pygame.display.update()
    clock.tick(60)








pygame.quit()
sys.exit()
