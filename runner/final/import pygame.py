import pygame
import sys
import os 

run = False



screen_w = 1000
screen_h = 1000

screen = pygame.display.set_mode((screen_w,screen_h))
clock = pygame.time.Clock()


def square():
    pass

def brush():
    pass

def line():
    pass





while run:
    
    for event in pygame.event.type():
        if event.type == pygame.QUIT():
            pygame.quit()
            run = False

    


    pygame.display.update()
    clock.tick(60)
pygame.quit()





