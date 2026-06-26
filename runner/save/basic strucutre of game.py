import sys
import pygame
import os

pygame.init()

#these to varibles not needed if you have, pygame.display.set_mode((0,0), pygame.FULLSCREEN)
screen_Width = 1375
screen_height = 725


screen = pygame.display.set_mode((screen_Width,screen_height))
pygame.display.set_caption("my game")
clock = pygame.time.Clock()

#load images



# so the display closes
run = True
while run:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False
pygame.quit()
sys.exit()

screen.fill("black")

pygame.display.update()
clock.tick(60)